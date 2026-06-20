from app.retriever import retrieve

results = retrieve(
    "How many casual leaves are allowed?"
)

print(results["documents"][0][0])