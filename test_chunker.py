from app.ingest import extract_text
from app.chunker import create_chunks

text = extract_text(
    "data/pdfs/leave_policy.pdf"
)

chunks = create_chunks(text)

print(f"Total chunks: {len(chunks)}")

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i}")
    print(chunk)