import pandas as pd
from src.embedding_pipeline import EmbeddingPipeline
from src.vector_store import VectorStore
import logging
import tqdm

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def populate_db():
    # Load data
    df = pd.read_csv("data/raw/creditcard.csv")
    
    # Filter for fraud cases only
    fraud_cases = df[df["Class"] == 1]
    # Limit to 100 cases for demo speed
    fraud_cases = fraud_cases.head(100)
    logger.info(f"Found {len(fraud_cases)} fraud cases to index.")
    
    # Initialize pipelines
    embedder = EmbeddingPipeline("config/config.yaml")
    store = VectorStore("config/config.yaml")
    
    # Process
    for _, row in tqdm.tqdm(fraud_cases.iterrows(), total=len(fraud_cases)):
        txn_dict = row.to_dict()
        
        # 1. Generate text rep (Abstract representation for PCA data)
        # In real life, we'd have metadata. Here we just describe the anomaly.
        text = f"Fraudulent transaction with Amount: ${txn_dict['Amount']:.2f}. Anomaly features: V1={txn_dict['V1']:.2f}, V2={txn_dict['V2']:.2f}..."
        
        # 2. Embed
        vector = embedder.embed_single(text)
        
        # 3. Upsert
        store.upsert_case(vector, txn_dict)
        
    logger.info("Vector DB population complete.")

if __name__ == "__main__":
    populate_db()
