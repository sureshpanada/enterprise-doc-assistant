import os

from app.ingest import extract_text
from app.chunker import create_chunks
from app.vector_store import collection
from app.embedder import model


# Clear old data
existing = collection.get()

if existing["ids"]:
    collection.delete(ids=existing["ids"])


pdf_folder = "data/pdfs"

total_chunks = 0

for file_name in os.listdir(pdf_folder):

    if not file_name.endswith(".pdf"):
        continue

    pdf_path = os.path.join(
        pdf_folder,
        file_name
    )

    print(f"Processing {file_name}")

    text = extract_text(pdf_path)

    chunks = create_chunks(text)

    for i, chunk in enumerate(chunks):

        embedding = model.encode(chunk).tolist()

        collection.add(
            ids=[f"{file_name}_{i}"],
            embeddings=[embedding],
            documents=[chunk],
            metadatas=[
                {
                    "source": file_name,
                    "chunk_id": i
                }
            ]
        )

    total_chunks += len(chunks)

print(f"\nLoaded {total_chunks} chunks successfully")