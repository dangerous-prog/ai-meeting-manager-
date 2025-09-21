from fastapi import APIRouter

router = APIRouter()

@router.post("/login")
def login(username: str, password: str):
    return {"access_token": "dummy-token", "token_type": "bearer"}
