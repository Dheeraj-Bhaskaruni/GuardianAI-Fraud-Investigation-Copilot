# GuardianAI-Fraud-Investigation-Copilot
# GuardianAI: Real-Time Fraud Detection & Investigation Copilot

**GuardianAI** is an industry-grade, end-to-end Machine Learning system designed to detect financial fraud in real-time and assist analysts with explainable AI reports.

## 🚀 Key Features
-   **Hybrid Intelligence**: Combines **XGBoost** (for high-precision scoring) with **Vector Search** (for contextual similarity).
-   **Real-Time Inference**: FastAPI-based architecture serving sub-second predictions.
-   **RAG (Retrieval-Augmented Generation)**: Retrieves similar past fraud cases to explain *why* a transaction is suspicious.
-   **MLOps Ready**: Includes MLflow tracking, Docker containerization, and config-driven pipelines.

## 🛠️ Tech Stack
-   **Core**: Python 3.9+, FastAPI
-   **ML**: scikit-learn, XGBoost, PyTorch
-   **Vector DB**: Qdrant (Local/Docker)
-   **Embeddings**: `all-MiniLM-L6-v2` (Sentence Transformers)
-   **Data**: Kaggle Credit Card Fraud Detection Dataset

## 📂 Project Structure
```
guardian_ai/
├── config/             # Centralized configuration
├── data/               # Raw and processed data
├── models/             # Trained models and pipelines
├── src/
│   ├── data_pipeline.py      # Preprocessing & Feature Engineering
│   ├── embedding_pipeline.py # Text-to-Vector generation
│   ├── vector_store.py       # Qdrant DB wrapper
│   ├── trainer.py            # Training loop with MLflow
│   ├── inference_service.py  # Real-time API
│   └── monitoring.py         # Drift detection
├── Dockerfile          # Deployment container
└── requirements.txt    # Dependencies
```

## 🐳 Docker Deployment

For production-grade deployment, the system is fully containerized.

### 1. Prerequisites
-   Docker Desktop / Docker Engine

### 2. Configuration
The system uses a `.env` file for secure credential management.
1.  Navigate to `guardian_ai/`.
2.  Ensure `.env` contains your `OPENAI_API_KEY`.

### 3. Execution
Launch the microservices stack:
```bash
cd guardian_ai
docker-compose up --build
```

-   **Dashboard**: [http://localhost:8501](http://localhost:8501)
-   **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🛠️ Local Development Setup

### 1. Setup
```bash
# Clone and install
python3 -m venv venv
source venv/bin/activate
pip install -r guardian_ai/requirements.txt
pip install -r guardian_ai/requirements.txt
```

### 2. Prepare Data
**Note**: The dataset is too large for GitHub. Only the `data_generator.py` is included.
1.  **Option A (Synthetic)**: Run the generator.
    ```bash
    python src/data_generator.py
    ```
2.  **Option B (Real Data)**: Download `creditcard.csv` from [Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) and place it in `guardian_ai/data/raw/`.

### 3. Train Model
```bash
# Download Kaggle Dataset
python download_data.py

# Train Model (Runs on real Credit Card Fraud data)
cd guardian_ai
export PYTHONPATH=$PYTHONPATH:$(pwd)/..
python src/trainer.py
```

### 3. Populate Vector Knowledge Base
```bash
# Index confirmed fraud cases for RAG
python src/populate_db.py
```

### 4. Run API
```bash
uvicorn src.inference_service:app --host 0.0.0.0 --port 8000
```

### 5. Test
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{
           "amount": 5000, 
           "merchant_category": "Electronics", 
           "device_type": "Mobile", 
           "location": "NY", 
           "timestamp": "2023-10-27T10:00:00",
           "age": 30
         }'
```
