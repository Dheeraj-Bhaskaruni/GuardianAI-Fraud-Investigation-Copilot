# GuardianAI System Workflow

This document explains the "Life of a Transaction" within the GuardianAI system.

## 1. Data Ingestion & Training
**Goal**: Teach the system to recognize fraud patterns.
-   **Input**: Kaggle Credit Card Fraud Dataset (284,807 transactions).
-   **Process**:
    1.  `data_pipeline.py` loads the CSV.
    2.  Features `V1`...`V28` (PCA components) and `Amount` are normalized.
    3.  `trainer.py` trains an **XGBoost Classifier** to predict `Class` (0=Legit, 1=Fraud).
    4.  The model achieves **~99% Precision** on the test set.
    5.  Artifacts (`fraud_classifier.pkl`, `preprocessor.pkl`) are saved.

## 2. Knowledge Base Creation (RAG Setup)
**Goal**: Give the system "memory" of past fraud.
-   **Process**:
    1.  `populate_db.py` filters for confirmed fraud cases (`Class == 1`).
    2.  It converts each case into a **Text Description** (e.g., "Fraud with Amount $500...").
    3.  `embedding_pipeline.py` uses a Transformer model (`all-MiniLM-L6-v2`) to turn this text into a **384-dimensional vector**.
    4.  These vectors are stored in **Qdrant** (Vector DB).

## 3. Real-Time Inference (The API)
**Goal**: Decide if a *new* transaction is fraud and explain why.
-   **Step 1: Scoring**
    -   API receives JSON data.
    -   XGBoost model calculates a **Fraud Probability** (e.g., 0.98).
-   **Step 2: Investigation (If Fraud > 0.75)**
    -   The system generates an embedding for the *new* transaction.
    -   It queries Qdrant: *"Find me the 3 most similar past fraud cases."*
    -   It returns these cases as the **Investigation Report**.
-   **Step 3: Response**
    -   The user gets back: `{"is_fraud": true, "report": "Similar to..."}`.

## Why This Architecture?
-   **XGBoost** is fast and accurate for structured data.
-   **Vector Search** provides context that a simple probability score cannot.
-   **FastAPI** ensures low latency for real-time payments.
