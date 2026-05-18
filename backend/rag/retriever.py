from backend.rag.embeddings import EmbeddingService
from backend.rag.vector_store_qdrant import QdrantVectorStore


class Retriever:
    """
    Semantic retriever for RAG.
    """

    def __init__(self):
        self.embeddings = EmbeddingService()
        self.vector_store = QdrantVectorStore()

    def retrieve(
        self,
        query: str,
        limit: int = 5,
    ):
        query_embedding = self.embeddings.embed_text(
            query
        )

        results = self.vector_store.search(
            query_vector=query_embedding,
            limit=limit,
        )

        return results