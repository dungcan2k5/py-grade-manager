import bcrypt
from fastapi import APIRouter, Depends, HTTPException
from database import get_db

router = APIRouter(
    prefix="/api/auth",
    tags=["Auth"],
)

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8"),
    )

@router.post("/login")
def login(username: str, password: str, conn=Depends(get_db)):
    with conn.cursor() as cursor:
        cursor.execute("SELECT full_name, role, password FROM accounts WHERE username = %s", (username,))
        account = cursor.fetchone()

        if not account or not verify_password(password, account["password"]):
            raise HTTPException(status_code=401, detail="Sai tài khoản hoặc mật khẩu")

    account.pop("password", None)
    return account
