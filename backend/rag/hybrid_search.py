from backend.rag.retriever import Retriever
from backend.rag.reranker import Reranker


class HybridSearch:
    """
    Hybrid semantic + keyword retrieval.
    """

    def __init__(self):
        self.retriever = Retriever()
        self.reranker = Reranker()

    def search(
        self,
        query: str,
        limit: int = 5,
    ):
        semantic_results = self.retriever.retrieve(
            query=query,
            limit=limit * 2,
        )

        reranked = self.reranker.rerank(
            query=query,
            documents=semantic_results,
        )

        return reranked[:limit]