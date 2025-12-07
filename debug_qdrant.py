from qdrant_client import QdrantClient
import logging

logging.basicConfig(level=logging.INFO)

try:
    client = QdrantClient(path="guardian_ai/data/qdrant_db")
    print("Methods:", dir(client))
    if hasattr(client, "search"):
        print("Has search")
    else:
        print("No search")
except Exception as e:
    print(e)
