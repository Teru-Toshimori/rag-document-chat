from fastapi import FastAPI

app = FastAPI(title="RAG Document Chat API")


@app.get("/")
def root():
    return {"message": "Backend is running!"}