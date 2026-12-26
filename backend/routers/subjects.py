import pymysql
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field, field_validator

from database import get_db

router = APIRouter(prefix="/api/subjects", tags=["Subjects"])


class SubjectPayload(BaseModel):
    subject_name: str = Field(..., min_length=1, max_length=255)

    @field_validator("subject_name")
    @classmethod
    def clean_subject_name(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Tên môn học không được để trống")
        return cleaned


@router.get("")
def list_subjects(
    username: str | None = Query(default=None, description="Chỉ lấy môn được phân công của giảng viên"),
    conn=Depends(get_db),
):
    filter_lecturer = False
    uname = (username or "").strip()
    with conn.cursor() as cursor:
        if uname:
            cursor.execute("SELECT role FROM accounts WHERE username = %s", (uname,))
            acc = cursor.fetchone()
            if acc and str(acc.get("role", "")).strip().lower() != "admin":
                filter_lecturer = True

        if filter_lecturer:
            sql = """
                SELECT
                    su.subject_id,
                    su.subject_name,
                    COUNT(m.id) AS mark_count
                FROM subjects su
                JOIN lecturer_subjects ls
                    ON ls.subject_id = su.subject_id AND ls.username = %s
                LEFT JOIN marks m ON m.subject_id = su.subject_id
                GROUP BY su.subject_id, su.subject_name
                ORDER BY su.subject_id ASC
            """
            cursor.execute(sql, (uname,))
        else:
            sql = """
                SELECT
                    su.subject_id,
                    su.subject_name,
                    COUNT(m.id) AS mark_count
                FROM subjects su
                LEFT JOIN marks m ON m.subject_id = su.subject_id
                GROUP BY su.subject_id, su.subject_name
                ORDER BY su.subject_id ASC
            """
            cursor.execute(sql)
        rows = cursor.fetchall()
    for row in rows:
        row["subject_id"] = int(row["subject_id"])
        row["mark_count"] = int(row["mark_count"])
    return rows


@router.post("", status_code=201)
def create_subject(payload: SubjectPayload, conn=Depends(get_db)):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT subject_id FROM subjects WHERE LOWER(subject_name) = LOWER(%s)",
            (payload.subject_name,),
        )
        if cursor.fetchone():
            raise HTTPException(status_code=409, detail="Tên môn học đã tồn tại")

        cursor.execute(
            "INSERT INTO subjects (subject_name) VALUES (%s)",
            (payload.subject_name,),
        )
        subject_id = cursor.lastrowid
        conn.commit()
    return {
        "subject_id": int(subject_id),
        "subject_name": payload.subject_name,
        "mark_count": 0,
    }


@router.put("/{subject_id}")
def update_subject(subject_id: int, payload: SubjectPayload, conn=Depends(get_db)):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT subject_id FROM subjects WHERE subject_id = %s",
            (subject_id,),
        )
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Không tìm thấy môn học")

        cursor.execute(
            "SELECT subject_id FROM subjects WHERE LOWER(subject_name) = LOWER(%s) AND subject_id <> %s",
            (payload.subject_name, subject_id),
        )
        if cursor.fetchone():
            raise HTTPException(status_code=409, detail="Tên môn học đã tồn tại")

        cursor.execute(
            "UPDATE subjects SET subject_name = %s WHERE subject_id = %s",
            (payload.subject_name, subject_id),
        )
        conn.commit()

        cursor.execute(
            """
            SELECT su.subject_id, su.subject_name, COUNT(m.id) AS mark_count
            FROM subjects su
            LEFT JOIN marks m ON m.subject_id = su.subject_id
            WHERE su.subject_id = %s
            GROUP BY su.subject_id, su.subject_name
            """,
            (subject_id,),
        )
        updated = cursor.fetchone()
    updated["subject_id"] = int(updated["subject_id"])
    updated["mark_count"] = int(updated["mark_count"])
    return updated


@router.delete("/{subject_id}")
def delete_subject(subject_id: int, conn=Depends(get_db)):
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM subjects WHERE subject_id = %s",
                (subject_id,),
            )
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Không tìm thấy môn học")
            conn.commit()
    except pymysql.err.IntegrityError as exc:
        conn.rollback()
        raise HTTPException(
            status_code=409,
            detail="Không thể xóa môn học đang có bản ghi điểm thi",
        ) from exc

    return {"message": "Đã xóa môn học", "subject_id": subject_id}
