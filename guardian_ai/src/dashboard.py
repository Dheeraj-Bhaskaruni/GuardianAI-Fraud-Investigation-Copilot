import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
import json

# Configuration
API_URL = "http://localhost:8000/predict"
DATA_PATH = "data/raw/creditcard.csv"

st.set_page_config(page_title="GuardianAI Dashboard", layout="wide")

st.title("🛡️ GuardianAI: Fraud Investigation Copilot")

# Sidebar for controls
st.sidebar.header("Controls")

@st.cache_data
def load_data():
    try:
        # Load a small sample to keep it light
        df = pd.read_csv(DATA_PATH)
        return df
    except Exception as e:
        st.error(f"Could not load data: {e}")
        return None

df = load_data()

if df is not None:
    st.sidebar.subheader("Simulation")
    if st.sidebar.button("Load Random Fraud Case", type="primary"):
        # Get a random fraud case (Class=1)
        fraud_df = df[df["Class"] == 1]
        if not fraud_df.empty:
            sample = fraud_df.sample(1).iloc[0]
            st.session_state['sample'] = sample
            # Explicitly update session state for inputs
            st.session_state['Time_Input'] = float(sample['Time'])
            st.session_state['Amount_Input'] = float(sample['Amount'])
            for i in range(1, 29):
                st.session_state[f"V{i}"] = float(sample[f"V{i}"])
        else:
            st.warning("No fraud cases found in dataset.")

    if st.sidebar.button("Load Random Legit Case"):
        # Get a random legit case (Class=0)
        legit_df = df[df["Class"] == 0]
        if not legit_df.empty:
            sample = legit_df.sample(1).iloc[0]
            st.session_state['sample'] = sample
            # Explicitly update session state for inputs
            st.session_state['Time_Input'] = float(sample['Time'])
            st.session_state['Amount_Input'] = float(sample['Amount'])
            for i in range(1, 29):
                st.session_state[f"V{i}"] = float(sample[f"V{i}"])

# Main Content
st.markdown("## 🕵️‍♂️ Fraud Investigation Console")

# Layout: Input on Left, Results on Right
col1, col2 = st.columns([1, 1.5], gap="large")

with col1:
    st.subheader("1. Transaction Details")
    st.caption("Review and modify the transaction parameters.")
    
    # Initialize session state defaults if not present
    if 'Time_Input' not in st.session_state: st.session_state['Time_Input'] = 0.0
    if 'Amount_Input' not in st.session_state: st.session_state['Amount_Input'] = 0.0
    for i in range(1, 29):
        if f"V{i}" not in st.session_state: st.session_state[f"V{i}"] = 0.0

    # Inputs
    c1, c2 = st.columns(2)
    with c1:
        time_input = st.number_input("Time (Sec)", key="Time_Input", help="Seconds elapsed since start.")
    with c2:
        amount_input = st.number_input("Amount ($)", key="Amount_Input", help="Transaction value.")
    
    with st.expander("Advanced Features (V1-V28)", expanded=False):
        st.caption("Anonymized Principal Components (Privacy Preserved)")
        input_data = {}
        # Create 4 columns for better layout
        cols = st.columns(4)
        for i in range(1, 29):
            key = f"V{i}"
            # Use the column index to distribute inputs
            with cols[(i-1) % 4]:
                # Value is handled by session_state key
                input_data[key] = st.number_input(key, key=key)

    st.markdown("---")
    analyze_btn = st.button("🚨 Analyze Transaction", type="primary", use_container_width=True)

with col2:
    st.subheader("2. AI Analysis Results")
    
    if analyze_btn:
        # Construct payload
        payload = {
            "Time": time_input,
            "Amount": amount_input,
            **input_data
        }
        
        try:
            with st.spinner("🤖 AI Agents are investigating..."):
                response = requests.post(API_URL, json=payload)
            
            if response.status_code == 200:
                result = response.json()
                
                # Metrics
                prob = result['fraud_probability']
                is_fraud = result['is_fraud']
                
                # Status Banner
                if is_fraud:
                    st.error(f"### 🔴 FRAUD DETECTED (Risk: {prob:.1%})")
                else:
                    st.success(f"### 🟢 TRANSACTION APPROVED (Risk: {prob:.1%})")
                
                # Gauge Chart
                fig = go.Figure(go.Indicator(
                    mode = "gauge+number",
                    value = prob * 100,
                    domain = {'x': [0, 1], 'y': [0, 1]},
                    title = {'text': "Fraud Probability Score", 'font': {'size': 20}},
                    gauge = {
                        'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
                        'bar': {'color': "red" if is_fraud else "green"},
                        'bgcolor': "white",
                        'borderwidth': 2,
                        'bordercolor': "gray",
                        'steps': [
                            {'range': [0, 50], 'color': "#e6f9e6"},
                            {'range': [50, 80], 'color': "#fff3cd"},
                            {'range': [80, 100], 'color': "#ffe6e6"}],
                        'threshold': {
                            'line': {'color': "black", 'width': 4},
                            'thickness': 0.75,
                            'value': prob * 100
                        }
                    }
                ))
                # Compact height
                fig.update_layout(height=250, margin=dict(l=20, r=20, t=40, b=20))
                st.plotly_chart(fig, use_container_width=True)
                
            else:
                st.error(f"API Error: {response.text}")
                st.info("Tip: Make sure the API is running with `./run_api.sh`")
                
        except Exception as e:
            st.error(f"Connection Error: {e}")
            st.warning("Is the API running? Try restarting `./run_api.sh`")

    # Investigation Report (Full Width)
    if analyze_btn and 'result' in locals() and response.status_code == 200:
        st.markdown("---")
        st.subheader("📋 AI Investigation Report")
        with st.container(border=True):
            # Escape dollar signs to prevent Streamlit from interpreting them as LaTeX math
            safe_report = result['investigation_report'].replace("$", "\$")
            st.markdown(safe_report)
            st.caption(f"Case ID: {result['transaction_id']}")

# Footer / About
st.markdown("---")
with st.expander("ℹ️ How GuardianAI Works (Architecture & Privacy)"):
    st.markdown("""
    ### System Architecture
    1.  **Input**: Transaction data is received (Time, Amount, V-features).
    2.  **XGBoost Model**: Calculates a raw probability score based on 284k past examples.
    3.  **Vector Database (Qdrant)**: If suspicious, the system searches for *similar past fraud cases* using embeddings.
    4.  **Generative AI (LLM)**: An AI Analyst reviews the current transaction + past similar cases to write the report above.
    
    ### Data Privacy
    -   **V1-V28 Features**: These are PCA-transformed variables. They hide sensitive user info (like Name, Location) while preserving the mathematical patterns needed for detection.
    """)
