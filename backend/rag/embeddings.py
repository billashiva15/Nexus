from typing import List

from sentence_transformers import SentenceTransformer


class EmbeddingService:
    """
    Embedding generator for semantic search.
    """

    def __init__(
        self,
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
    ):
        self.model = SentenceTransformer(model_name)

    def embed_text(
        self,
        text: str,
    ) -> List[float]:
        embedding = self.model.encode(text)

        return embedding.tolist()

    def embed_documents(
        self,
        documents: List[str],
    ) -> List[List[float]]:
        embeddings = self.model.encode(documents)

        return embeddings.tolist()