from typing import List, Dict


class TextChunker:
    """
    Splits large documents into chunks.
    """

    def __init__(
        self,
        chunk_size: int = 500,
        overlap: int = 50,
    ):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def split_text(
        self,
        text: str,
    ) -> List[str]:
        chunks = []

        start = 0

        while start < len(text):
            end = start + self.chunk_size

            chunk = text[start:end]

            chunks.append(chunk)

            start += self.chunk_size - self.overlap

        return chunks

    def chunk_documents(
        self,
        documents: List[Dict],
    ) -> List[Dict]:
        chunked_documents = []

        for document in documents:
            chunks = self.split_text(
                document["content"]
            )

            for index, chunk in enumerate(chunks):
                chunked_documents.append(
                    {
                        "chunk_id": f"{document['document_name']}_{index}",
                        "text": chunk,
                        "source": document["source"],
                        "document_name": document["document_name"],
                    }
                )

        return chunked_documents