from google.cloud import storage
import os


class StorageService:

    def __init__(self):
        self.client = storage.Client()
        self.bucket = self.client.bucket(
            os.getenv("GCS_BUCKET_NAME")
        )

    def upload_pdf(self, file_bytes: bytes, filename: str):

        blob = self.bucket.blob(filename)

        blob.upload_from_string(
            file_bytes,
            content_type="application/pdf"
        )

        return f"gs://{self.bucket.name}/{filename}"