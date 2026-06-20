from app.vector_store import collection

query = "What is the annual entitlement for Casual Leave?"

results = collection.query(
    query_texts=[query],
    n_results=2
)

for i, doc in enumerate(results["documents"][0]):
    print(f"\nResult {i+1}")
    print(doc)