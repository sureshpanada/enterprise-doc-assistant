import chromadb

client = chromadb.PersistentClient(
    path="data/vector_db"
)

collection = client.get_or_create_collection(
    name="documents"
)