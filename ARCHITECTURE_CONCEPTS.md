# 🏗️ System Architecture & Concepts

## 1. Feature Engineering: PCA Transformation
The dataset utilizes **Principal Component Analysis (PCA)** to reduce dimensionality and protect user privacy.
-   **V1-V28**: These are orthogonal projections of the original features (e.g., location, device, user behavior).
-   **Privacy Compliance**: By transforming raw data into principal components, the dataset adheres to data protection regulations (e.g., GDPR) while retaining the statistical variance required for anomaly detection.
-   **Time & Amount**: These are the only features preserved in their original scale, as they are critical for temporal and monetary pattern analysis.

## 2. Hybrid AI Architecture
GuardianAI employs a dual-model approach to maximize precision and explainability:

### Component A: Gradient Boosting (XGBoost)
-   **Role**: High-speed classification.
-   **Function**: Analyzes the numerical feature vector (`V1-V28`, `Time`, `Amount`) to output a fraud probability score.
-   **Advantage**: State-of-the-art performance on tabular data.

### Component B: Vector Retrieval (RAG)
-   **Role**: Contextual analysis and explainability.
-   **Function**:
    1.  Converts the transaction into a dense vector embedding.
    2.  Queries the **Qdrant** vector database for semantically similar historical fraud cases.
    3.  Retrieves the top-k matches to provide "precedent" for the current investigation.

## 3. Generative AI Analyst (LLM)
-   **Role**: Automated reporting.
-   **Function**: Synthesizes the quantitative risk score from XGBoost and the qualitative context from Vector Retrieval.
-   **Output**: Generates a structured, human-readable investigation report, recommending specific actions based on historical patterns.

## 4. Containerization (Docker)
The system is fully containerized to ensure reproducibility:
-   **Isolation**: Each service (API, DB, Dashboard) runs in its own environment.
-   **Scalability**: The microservices architecture allows independent scaling of components.
-   **Portability**: Eliminates environment-specific dependency issues ("works on my machine").

## 5. Security: API Key Management
-   **Environment Variables**: Sensitive credentials (e.g., OpenAI API Key) are injected via environment variables at runtime.
-   **Best Practice**: Keys are never hardcoded in the source repository, preventing accidental exposure in version control.
