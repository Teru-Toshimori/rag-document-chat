from fastapi import APIRouter

from app.services.gemini_service import GeminiService

router = APIRouter()

service = GeminiService()


@router.get("/gemini/test")
def gemini_test():

    text = service.test()

    return {
        "response": text
    }