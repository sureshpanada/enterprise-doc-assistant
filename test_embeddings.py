from app.embedder import model

embedding = model.encode(
    "Casual Leave 12 days"
)

print(type(embedding))
print(len(embedding))