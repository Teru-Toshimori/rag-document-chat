from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="RAG Document Chat API")


class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    answer: str


@app.get("/")
def root():
    return {"message": "Backend is running!"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    return ChatResponse(
        answer=f"ダミー回答：『{request.question}』を受け取りました。"
    )