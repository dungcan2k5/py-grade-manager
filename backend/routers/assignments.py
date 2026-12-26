from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from database import get_db

router = APIRouter(prefix="/api/assignments", tags=["Assignments"])


class AssignmentUpdate(BaseModel):
    subject_ids: list[int] = Field(default_factory=list)


@router.get("")
def list_assignments(
    username: str | None = Query(default=None, description="Lọc môn được phân công theo giảng viên"),
    conn=Depends(get_db),
):
    sql = """
        SELECT
            ls.username,
            ls.subject_id,
            su.subject_name
        FROM lecturer_subjects ls
        JOIN subjects su ON su.subject_id = ls.subject_id
        WHERE 1 = 1
    """
    params: list = []
    if username and username.strip():
        sql += " AND ls.username = %s"
        params.append(username.strip())
    sql += " ORDER BY ls.username ASC, ls.subject_id ASC"

    with conn.cursor() as cursor:
        cursor.execute(sql, tuple(params))
        rows = cursor.fetchall()
    for row in rows:
        row["subject_id"] = int(row["subject_id"])
    return rows


@router.put("/{username}")
def set_assignments(username: str, payload: AssignmentUpdate, conn=Depends(get_db)):
    unique_ids = sorted({int(sid) for sid in payload.subject_ids})

    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT username, role FROM accounts WHERE username = %s",
            (username,),
        )
        account = cursor.fetchone()
        if not account:
            raise HTTPException(status_code=404, detail="Không tìm thấy tài khoản")
        if str(account.get("role", "")).strip().lower() == "admin":
            raise HTTPException(
                status_code=400,
                detail="Tài khoản Admin mặc định có quyền trên tất cả môn học",
            )

        if unique_ids:
            placeholders = ", ".join(["%s"] * len(unique_ids))
            cursor.execute(
                f"SELECT subject_id FROM subjects WHERE subject_id IN ({placeholders})",
                tuple(unique_ids),
            )
            found_ids = {int(r["subject_id"]) for r in cursor.fetchall()}
            missing = [sid for sid in unique_ids if sid not in found_ids]
            if missing:
                raise HTTPException(
                    status_code=404,
                    detail=f"Không tìm thấy môn học có mã: {missing}",
                )

        cursor.execute(
            "DELETE FROM lecturer_subjects WHERE username = %s",
            (username,),
        )
        for sid in unique_ids:
            cursor.execute(
                "INSERT INTO lecturer_subjects (username, subject_id) VALUES (%s, %s)",
                (username, sid),
            )
        conn.commit()

    return {"username": username, "subject_ids": unique_ids}
