import os

from google import genai
from google.genai import types


class GeminiService:

    def __init__(self):

        self.client = genai.Client(
            vertexai=True,
            project=os.getenv("GCP_PROJECT_ID"),
            location="us-central1",
        )

        self.model = os.getenv("GEMINI_MODEL")

    def analyze_pdf(self, gcs_uri: str):

        response = self.client.models.generate_content(

            model=self.model,

            contents=[
                types.Part.from_uri(
                    file_uri=gcs_uri,
                    mime_type="application/pdf",
                ),
                """
                このPDFを読み、
                内容をそのままテキスト化してください。
                要約は不要です。
                """
            ],
        )

        return response.text