from fastapi import APIRouter, UploadFile, File
import tempfile
from app.services.transcription import transcribe_audio

router = APIRouter()

@router.get("/test")
def test_transcripts():
    return {"message": "Transcripts router is working!"}

@router.post("/upload-audio")
async def upload_audio(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    transcript_text = transcribe_audio(tmp_path)
    return {"transcript": transcript_text}
