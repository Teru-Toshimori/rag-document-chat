from fastapi import FastAPI
from pydantic import BaseModel
from app.api.upload import router as upload_router
from app.api.gemini import router as gemini_router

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

app.include_router(upload_router)
app.include_router(gemini_router)