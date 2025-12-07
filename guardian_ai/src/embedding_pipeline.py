from sentence_transformers import SentenceTransformer
from typing import List, Dict, Any
import yaml
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmbeddingPipeline:
    def __init__(self, config_path: str = "config/config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        
        model_name = self.config["vector_db"]["embedding_model"]
        logger.info(f"Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)

    def generate_text_representation(self, transaction: Dict[str, Any]) -> str:
        """
        Converts a structured transaction into a semantic string for embedding.
        This is crucial for RAG.
        """
        # Example: "User X made a $500 purchase at Apple Store in NY using iPhone 12."
        text = (
            f"Transaction of ${transaction.get('amount')} "
            f"at {transaction.get('merchant_category')} "
            f"via {transaction.get('device_type')}. "
            f"Location: {transaction.get('location')}."
        )
        return text

    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Generates embeddings for a batch of texts."""
        embeddings = self.model.encode(texts)
        return embeddings.tolist()

    def embed_single(self, text: str) -> List[float]:
        """Generates embedding for a single text."""
        embedding = self.model.encode(text)
        return embedding.tolist()

if __name__ == "__main__":
    embedder = EmbeddingPipeline()
    sample = {"amount": 500, "merchant_category": "Electronics", "device_type": "Mobile", "location": "NY"}
    text = embedder.generate_text_representation(sample)
    vector = embedder.embed_single(text)
    print(f"Vector dimension: {len(vector)}")
