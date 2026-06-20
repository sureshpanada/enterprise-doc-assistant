from app.retriever import retrieve
from app.llm import generate_answer


def answer(question: str):
    citations = []

    results = retrieve(
        question,
        n_results=2
    )

    documents = results["documents"][0]
    for item in results["metadatas"][0]:
        citations.append(
            {
                "source": item["source"],
                "chunk_id": item["chunk_id"]
            }
        )
        
    context = "\n\n".join(documents)

    llm_answer = generate_answer(
        context,
        question
    )

    return {
        "answer": llm_answer,
        "citations": citations
    }