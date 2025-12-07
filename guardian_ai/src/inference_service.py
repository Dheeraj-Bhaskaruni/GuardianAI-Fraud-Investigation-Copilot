from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
import pandas as pd
import joblib
import yaml
import logging
from src.data_pipeline import DataPipeline
from src.embedding_pipeline import EmbeddingPipeline
from src.vector_store import VectorStore
from src.llm_agent import LLMAgent

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="GuardianAI Fraud Detection API")

# Load Resources
config_path = "config/config.yaml"
with open(config_path, "r") as f:
    config = yaml.safe_load(f)

# Global variables for models (loaded on startup)
model = None
preprocessor = None
embedder = None
vector_store = None
llm_agent = None
loading_error = None  # Capture error for debugging

class TransactionRequest(BaseModel):
    Time: float
    Amount: float
    # V1-V28 are anonymized PCA features
    V1: float
    V2: float
    V3: float
    V4: float
    V5: float
    V6: float
    V7: float
    V8: float
    V9: float
    V10: float
    V11: float
    V12: float
    V13: float
    V14: float
    V15: float
    V16: float
    V17: float
    V18: float
    V19: float
    V20: float
    V21: float
    V22: float
    V23: float
    V24: float
    V25: float
    V26: float
    V27: float
    V28: float

class PredictionResponse(BaseModel):
    transaction_id: str
    fraud_probability: float
    is_fraud: bool
    investigation_report: str = None

@app.on_event("startup")
def load_artifacts():
    global model, preprocessor, embedder, vector_store, llm_agent, loading_error
    logger.info("Loading models and pipelines...")
    try:
        import os
        # Debug: Check files
        if not os.path.exists("models/fraud_classifier.pkl"):
            raise FileNotFoundError(f"Model file not found. CWD: {os.getcwd()}, Contents: {os.listdir('.')}, Models: {os.listdir('models') if os.path.exists('models') else 'No models dir'}")

        model = joblib.load("models/fraud_classifier.pkl")
        preprocessor = joblib.load("models/preprocessor.pkl")
        embedder = EmbeddingPipeline(config_path)
        vector_store = VectorStore(config_path)
        llm_agent = LLMAgent(config_path)
    except Exception as e:
        loading_error = str(e)
        logger.warning(f"Could not load models: {e}")

@app.post("/predict", response_model=PredictionResponse)
async def predict(request: TransactionRequest, background_tasks: BackgroundTasks):
    # Strict check: If ANY component failed, or if we captured an error, return 503
    if loading_error or not (model and preprocessor and embedder and vector_store):
        detail_msg = f"Service not ready. Loading Error: {loading_error or 'Unknown initialization failure'}"
        raise HTTPException(status_code=503, detail=detail_msg)

    # 1. Prepare Data
    data = pd.DataFrame([request.dict()])
    
    # 2. Preprocess
    try:
        features = preprocessor.transform(data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Preprocessing error: {e}")

    # 3. Predict
    prob = model.predict_proba(features)[0][1]
    is_fraud = prob >= config["model"]["threshold"]
    
    report = "Auto-approved."
    
    # 4. Conditional RAG & Investigation
    if is_fraud:
        # Generate embedding
        # For real data, we construct a description string
        text_rep = f"Fraudulent transaction with Amount: ${request.Amount:.2f}. Anomaly features: V1={request.V1:.2f}..."
        vector = embedder.embed_single(text_rep)
        
        # Retrieve similar cases
        similar_cases = vector_store.search_similar(vector)
        
        # Generate Report using LLM Agent
        try:
            if llm_agent:
                report = llm_agent.generate_report(request.dict(), similar_cases)
            else:
                report = "LLM Agent not initialized. Check server logs."
        except Exception as e:
            logger.error(f"LLM Generation Error: {e}")
            report = f"Error generating report: {str(e)}"

    return PredictionResponse(
        transaction_id="txn_123", # Generate or pass ID
        fraud_probability=float(prob),
        is_fraud=bool(is_fraud),
        investigation_report=report
    )

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def root():
    return {"message": "GuardianAI API is running. Use /predict endpoint or the Dashboard."}
