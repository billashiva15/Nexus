from typing import Any, Dict, List

from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct

from backend.config import get_settings

settings = get_settings()


class QdrantTool:
    """
    Qdrant vector database MCP tool.
    """

    def __init__(self):
        self.client = QdrantClient(url=settings.QDRANT_URL)

    def search(
        self,
        collection_name: str,
        query_vector: List[float],
        limit: int = 5,
    ) -> List[Dict[str, Any]]:
        results = self.client.search(
            collection_name=collection_name,
            query_vector=query_vector,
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

    def upsert(
        self,
        collection_name: str,
        points: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        qdrant_points = [
            PointStruct(
                id=point["id"],
                vector=point["vector"],
                payload=point.get("payload", {}),
            )
            for point in points
        ]

        self.client.upsert(
            collection_name=collection_name,
            points=qdrant_points,
        )

        return {
            "collection_name": collection_name,
            "points_inserted": len(points),
        }