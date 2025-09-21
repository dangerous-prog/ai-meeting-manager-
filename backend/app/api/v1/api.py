from fastapi import APIRouter
from app.api.v1.endpoints import auth, user, meeting, transcript

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(user.router, prefix="/users", tags=["Users"])
api_router.include_router(meeting.router, prefix="/meetings", tags=["Meetings"])
api_router.include_router(transcript.router, prefix="/transcripts", tags=["Transcripts"])
