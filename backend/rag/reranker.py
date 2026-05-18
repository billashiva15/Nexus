class Reranker:
    """
    Lightweight reranker for retrieved documents.
    """

    def rerank(
        self,
        query: str,
        documents: list,
    ):
        query_words = query.lower().split()

        scored_documents = []

        for document in documents:
            text = document["payload"]["text"].lower()

            score = sum(
                word in text
                for word in query_words
            )

            scored_documents.append(
                (
                    score,
                    document,
                )
            )

        scored_documents.sort(
            key=lambda item: item[0],
            reverse=True,
        )

        return [
            item[1]
            for item in scored_documents
        ]