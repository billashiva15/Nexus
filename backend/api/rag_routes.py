from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/rag", tags=["RAG"])


class RAGQuery(BaseModel):
    query: str
    top_k: int = 5


@router.post("/query")
def rag_query(request: RAGQuery):
    return {
        "status": "success",
        "query": request.query,
        "top_k": request.top_k,
        "retrieved_context": [],
        "answer": (
            "RAG route is ready. Next step: connect document loader, embeddings, "
            "Qdrant vector store, retriever, and response generator."
        ),
    }


@router.post("/ingest")
def ingest_documents():
    return {
        "status": "success",
        "message": "Document ingestion endpoint ready.",
        "documents_path": "data/documents",
    }