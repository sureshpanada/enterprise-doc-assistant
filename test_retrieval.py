from app.vector_store import collection

results = collection.get()

print("Documents stored:", len(results["documents"]))

for doc in results["documents"]:
    print("-" * 50)
    print(doc[:200])