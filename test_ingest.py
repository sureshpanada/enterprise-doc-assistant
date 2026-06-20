from app.ingest import extract_text

text = extract_text(
    "data/pdfs/leave_policy.pdf"
)

print(text);