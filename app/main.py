from fastapi import FastAPI
from app.models import QuestionRequest
from app.qa import answer

app = FastAPI(
    title="Enterprise Document Q&A Assistant"
)

@app.get("/health")
def health():
    return {
        "status": "UP"
    }

@app.post("/ask")
def ask(request: QuestionRequest):

    return answer(
        request.question
    )