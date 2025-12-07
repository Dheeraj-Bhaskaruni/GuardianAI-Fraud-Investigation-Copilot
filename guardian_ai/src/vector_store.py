from qdrant_client import QdrantClient
from qdrant_client.http import models
from typing import List, Dict, Any
import yaml
import logging
import uuid

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VectorStore:
    def __init__(self, config_path: str = "config/config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        
        try:
            self.client = QdrantClient(
                host=self.config["vector_db"]["host"],
                port=self.config["vector_db"]["port"]
            )
            # Test connection
            self.client.get_collections()
        except Exception as e:
            logger.warning(f"Could not connect to Qdrant server: {e}. Falling back to local mode.")
            self.client = QdrantClient(path="guardian_ai/data/qdrant_db")
        
        self.collection_name = self.config["vector_db"]["collection_name"]
        self.vector_size = self.config["vector_db"]["vector_size"]
        
        self._ensure_collection()

    def _ensure_collection(self):
        """Creates collection if it doesn't exist."""
        collections = self.client.get_collections()
        exists = any(c.name == self.collection_name for c in collections.collections)
        
        if not exists:
            logger.info(f"Creating collection {self.collection_name}")
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(
                    size=self.vector_size,
                    distance=models.Distance.COSINE
                )
            )

    def upsert_case(self, vector: List[float], metadata: Dict[str, Any]):
        """Inserts or updates a case in the vector DB."""
        point_id = str(uuid.uuid4())
        self.client.upsert(
            collection_name=self.collection_name,
            points=[
                models.PointStruct(
                    id=point_id,
                    vector=vector,
                    payload=metadata
                )
            ]
        )
        logger.info(f"Upserted point {point_id}")

    def search_similar(self, vector: List[float], limit: int = 3) -> List[Dict[str, Any]]:
        """Searches for similar cases."""
        results = self.client.query_points(
            collection_name=self.collection_name,
            query=vector,
            limit=limit
        ).points
        return [
            {"score": hit.score, "payload": hit.payload}
            for hit in results
        ]

if __name__ == "__main__":
    # Ensure Qdrant is running before executing this
    # store = VectorStore()
    pass
