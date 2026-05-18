from typing import Any, Dict, List
from uuid import uuid4

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

from backend.config import get_settings
from backend.llm.embeddings_client import EmbeddingsClient

settings = get_settings()


class VectorMemory:
    """
    Vector memory using Qdrant for semantic recall.
    """

    def __init__(
        self,
        collection_name: str = "nexus_vector_memory",
        vector_size: int = 384,
    ):
        self.collection_name = collection_name
        self.vector_size = vector_size
        self.client = QdrantClient(url=settings.QDRANT_URL)
        self.embeddings = EmbeddingsClient()

        self._ensure_collection()

    def _ensure_collection(self) -> None:
        collections = self.client.get_collections().collections
        existing = [collection.name for collection in collections]

        if self.collection_name not in existing:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=self.vector_size,
                    distance=Distance.COSINE,
                ),
            )

    def save_memory(
        self,
        text: str,
        metadata: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        vector = self.embeddings.embed_text(text)
        point_id = str(uuid4())

        self.client.upsert(
            collection_name=self.collection_name,
            points=[
                PointStruct(
                    id=point_id,
                    vector=vector,
                    payload={
                        "text": text,
                        **(metadata or {}),
                    },
                )
            ],
        )

        return {
            "status": "success",
            "point_id": point_id,
            "collection": self.collection_name,
        }

    def search_memory(
        self,
        query: str,
        limit: int = 5,
    ) -> List[Dict[str, Any]]:
        vector = self.embeddings.embed_text(query)

        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=vector,
            limit=limit,
        )

        return [
            {
                "id": result.id,
                "score": result.score,
                "payload": result.payload,
            }
            for result in results
        ]