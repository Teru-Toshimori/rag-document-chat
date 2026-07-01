from fastapi import APIRouter, UploadFile, File

from app.services.storage_service import StorageService
from app.services.gemini_service import GeminiService

router = APIRouter()

storage = StorageService()
gemini = GeminiService()


@router.post("/upload")
async def upload(file: UploadFile = File(...)):

    file_bytes = await file.read()

    gcs_uri = storage.upload_pdf(
        file_bytes,
        file.filename
    )

    text = gemini.analyze_pdf(gcs_uri)

    return {
        "filename": file.filename,
        "gcs_uri": gcs_uri,
        "text": text
    }