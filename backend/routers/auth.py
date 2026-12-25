from fastapi import APIRouter

router = APIRouter(
    prefix="/api/auth",
    tags=["Auth"],
)

@router.post("/login")
def login(username: str, password: str):
    pass