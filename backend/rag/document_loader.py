from pathlib import Path
from typing import List, Dict


class DocumentLoader:
    """
    Loads business documents for RAG pipeline.
    """

    def __init__(
        self,
        documents_path: str = "data/documents",
    ):
        self.documents_path = Path(documents_path)

    def load_documents(self) -> List[Dict]:
        documents = []

        if not self.documents_path.exists():
            return documents

        for file in self.documents_path.glob("*.txt"):
            try:
                content = file.read_text(
                    encoding="utf-8"
                )

                documents.append(
                    {
                        "document_name": file.name,
                        "content": content,
                        "source": str(file),
                    }
                )

            except Exception:
                continue

        return documents