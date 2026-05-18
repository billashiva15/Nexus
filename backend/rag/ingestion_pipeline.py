from backend.rag.document_loader import DocumentLoader
from backend.rag.chunking import TextChunker
from backend.rag.embeddings import EmbeddingService
from backend.rag.vector_store_qdrant import QdrantVectorStore


class IngestionPipeline:
    """
    End-to-end RAG ingestion pipeline.
    """

    def __init__(self):
        self.loader = DocumentLoader()

        self.chunker = TextChunker()

        self.embeddings = EmbeddingService()

        self.vector_store = QdrantVectorStore()

    def run(self):
        print("Loading documents...")

        documents = self.loader.load_documents()

        print(
            f"Loaded {len(documents)} documents."
        )

        print("Chunking documents...")

        chunks = self.chunker.chunk_documents(
            documents
        )

        print(
            f"Generated {len(chunks)} chunks."
        )

        print("Generating embeddings...")

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = self.embeddings.embed_documents(
            texts
        )

        embedded_documents = []

        for chunk, embedding in zip(
            chunks,
            embeddings,
        ):
            embedded_documents.append(
                {
                    **chunk,
                    "embedding": embedding,
                }
            )

        print("Uploading to Qdrant...")

        result = self.vector_store.add_documents(
            embedded_documents
        )

        print(result)

        return result


if __name__ == "__main__":
    pipeline = IngestionPipeline()
    pipeline.run()