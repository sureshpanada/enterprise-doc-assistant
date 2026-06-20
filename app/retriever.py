from app.vector_store import collection


def retrieve(question, n_results=2):

    results = collection.query(
        query_texts=[question],
        n_results=n_results
    )

    return results