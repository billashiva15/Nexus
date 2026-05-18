from typing import Dict, List
from uuid import uuid4

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    PointStruct,
    VectorParams,
)

from backend.config import get_settings

settings = get_settings()


class QdrantVectorStore:
    """
    Qdrant vector database service.
    """

    def __init__(
        self,
        collection_name: str = "nexus_rag",
        vector_size: int = 384,
    ):
        self.collection_name = collection_name

        self.client = QdrantClient(
            url=settings.QDRANT_URL
        )

        self._create_collection(
            vector_size
        )

    def _create_collection(
        self,
        vector_size: int,
    ):
        collections = self.client.get_collections().collections

        existing = [
            collection.name
            for collection in collections
        ]

        if self.collection_name not in existing:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=vector_size,
                    distance=Distance.COSINE,
                ),
            )

    def add_documents(
        self,
        documents: List[Dict],
    ):
        points = []

        for document in documents:
            points.append(
                PointStruct(
                    id=str(uuid4()),
                    vector=document["embedding"],
                    payload={
                        "text": document["text"],
                        "source": document["source"],
                        "document_name": document["document_name"],
                    },
                )
            )

        self.client.upsert(
            collection_name=self.collection_name,
            points=points,
        )

        return {
            "status": "success",
            "documents_indexed": len(points),
        }

    def search(
        self,
        query_vector: List[float],
        limit: int = 5,
    ):
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=limit,
        )

        return [
            {
                "score": result.score,
                "payload": result.payload,
            }
            for result in results
        ]