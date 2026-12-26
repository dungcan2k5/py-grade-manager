import bcrypt
import pymysql
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field, field_validator

from database import get_db

ROLE_ADMIN = "admin"
ROLE_LECTURER = "Giảng viên"

router = APIRouter(prefix="/api/auth", tags=["Auth"])
accounts_router = APIRouter(prefix="/api/accounts", tags=["Accounts"])


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    try:
        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        )
    except ValueError:
        return False


class LoginRequest(BaseModel):
    username: str = Field(..., min_length=1, max_length=50)
    password: str = Field(..., min_length=1)

    @field_validator("username")
    @classmethod
    def strip_username(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Tên đăng nhập không được để trống")
        return cleaned


class RegisterRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    full_name: str = Field(..., min_length=1, max_length=255)
    password: str = Field(..., min_length=6, max_length=128)

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned or not cleaned.replace("_", "").isalnum() or " " in cleaned:
            raise ValueError("Tên đăng nhập chỉ gồm chữ, số và dấu gạch dưới (_)")
        return cleaned

    @field_validator("full_name")
    @classmethod
    def strip_full_name(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Họ và tên không được để trống")
        return cleaned


class AccountCreate(RegisterRequest):
    role: str = Field(default=ROLE_LECTURER, max_length=20)

    @field_validator("role")
    @classmethod
    def normalize_role(cls, value: str) -> str:
        return ROLE_ADMIN if value.strip().lower() == ROLE_ADMIN else ROLE_LECTURER


@router.post("/login")
def login(payload: LoginRequest, conn=Depends(get_db)):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT username, full_name, role, password FROM accounts WHERE username = %s",
            (payload.username,),
        )
        account = cursor.fetchone()

    if not account or not verify_password(payload.password, account["password"]):
        raise HTTPException(status_code=401, detail="Sai tài khoản hoặc mật khẩu")

    account.pop("password", None)
    return account


@router.post("/register", status_code=201)
def register_lecturer(payload: RegisterRequest, conn=Depends(get_db)):
    """Đăng ký tài khoản Giảng viên ở màn hình đăng nhập."""
    hashed = hash_password(payload.password)
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT username FROM accounts WHERE username = %s",
            (payload.username,),
        )
        if cursor.fetchone():
            raise HTTPException(status_code=409, detail="Tên đăng nhập đã tồn tại")

        cursor.execute(
            """
            INSERT INTO accounts (username, password, full_name, role)
            VALUES (%s, %s, %s, %s)
            """,
            (payload.username, hashed, payload.full_name, ROLE_LECTURER),
        )
        conn.commit()

    return {
        "username": payload.username,
        "full_name": payload.full_name,
        "role": ROLE_LECTURER,
    }


@accounts_router.get("")
def list_accounts(conn=Depends(get_db)):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT username, full_name, role FROM accounts ORDER BY username ASC"
        )
        accounts = cursor.fetchall()
        cursor.execute(
            """
            SELECT ls.username, ls.subject_id, su.subject_name
            FROM lecturer_subjects ls
            JOIN subjects su ON su.subject_id = ls.subject_id
            ORDER BY ls.subject_id ASC
            """
        )
        assigns = cursor.fetchall()

    by_user: dict[str, list[dict]] = {}
    for row in assigns:
        by_user.setdefault(row["username"], []).append(
            {"subject_id": int(row["subject_id"]), "subject_name": row["subject_name"]}
        )

    for acc in accounts:
        items = by_user.get(acc["username"], [])
        acc["subject_ids"] = [i["subject_id"] for i in items]
        acc["subject_names"] = [i["subject_name"] for i in items]
    return accounts


@accounts_router.post("", status_code=201)
def create_account(payload: AccountCreate, conn=Depends(get_db)):
    hashed = hash_password(payload.password)
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT username FROM accounts WHERE username = %s",
            (payload.username,),
        )
        if cursor.fetchone():
            raise HTTPException(status_code=409, detail="Tên đăng nhập đã tồn tại")

        cursor.execute(
            """
            INSERT INTO accounts (username, password, full_name, role)
            VALUES (%s, %s, %s, %s)
            """,
            (payload.username, hashed, payload.full_name, payload.role),
        )
        conn.commit()

    return {
        "username": payload.username,
        "full_name": payload.full_name,
        "role": payload.role,
    }


@accounts_router.delete("/{username}")
def delete_account(username: str, conn=Depends(get_db)):
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM accounts WHERE username = %s", (username,))
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Không tìm thấy tài khoản")
            conn.commit()
    except pymysql.err.IntegrityError as exc:
        conn.rollback()
        raise HTTPException(
            status_code=409,
            detail="Không thể xóa tài khoản đã có lịch sử nhập điểm trong hệ thống",
        ) from exc

    return {"message": "Đã xóa tài khoản", "username": username}
