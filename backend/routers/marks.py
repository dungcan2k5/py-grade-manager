from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field, field_validator

from database import get_db

router = APIRouter(
    prefix="/api/marks",
    tags=["Marks"],
)


class MarkCreate(BaseModel):
    student_id: str = Field(..., min_length=1, max_length=8)
    full_name: str = Field(..., min_length=1, max_length=255)
    subject_id: int
    mark: float = Field(..., ge=0.0, le=10.0)
    status: Literal["Cấm thi", ""] = ""

    @field_validator("student_id", "full_name")
    @classmethod
    def strip_required(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Không được để trống")
        return cleaned


class MarkUpdate(BaseModel):
    mark: float = Field(..., ge=0.0, le=10.0)
    status: Literal["Cấm thi", ""] = ""
    full_name: str | None = Field(default=None, min_length=1, max_length=255)

    @field_validator("full_name")
    @classmethod
    def strip_optional(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Không được để trống")
        return cleaned


def _format_row(row: dict) -> dict:
    row["mark"] = float(row["mark"])
    return row


@router.get("")
def list_marks(
    q: str | None = Query(default=None, description="Tìm theo mã SV hoặc họ tên"),
    subject_id: int | None = Query(default=None, description="Lọc theo mã môn học"),
    conn=Depends(get_db),
):
    sql = """
        SELECT
            m.id,
            m.student_id,
            st.full_name,
            m.subject_id,
            su.subject_name,
            m.mark,
            m.status
        FROM marks m
        JOIN students st ON st.student_id = m.student_id
        JOIN subjects su ON su.subject_id = m.subject_id
        WHERE 1 = 1
    """
    params: list = []

    if q and q.strip():
        keyword = f"%{q.strip()}%"
        sql += " AND (m.student_id LIKE %s OR st.full_name LIKE %s)"
        params.extend([keyword, keyword])

    if subject_id is not None:
        sql += " AND m.subject_id = %s"
        params.append(subject_id)

    sql += " ORDER BY m.id ASC"

    with conn.cursor() as cursor:
        cursor.execute(sql, tuple(params))
        rows = cursor.fetchall()

    return [_format_row(row) for row in rows]


@router.post("", status_code=201)
def create_mark(payload: MarkCreate, conn=Depends(get_db)):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT subject_id FROM subjects WHERE subject_id = %s",
            (payload.subject_id,),
        )
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Không tìm thấy môn học")

        cursor.execute(
            "SELECT student_id FROM students WHERE student_id = %s",
            (payload.student_id,),
        )
        if not cursor.fetchone():
            cursor.execute(
                "INSERT INTO students (student_id, full_name) VALUES (%s, %s)",
                (payload.student_id, payload.full_name),
            )

        cursor.execute(
            """
            INSERT INTO marks (student_id, subject_id, mark, status)
            VALUES (%s, %s, %s, %s)
            """,
            (payload.student_id, payload.subject_id, payload.mark, payload.status),
        )
        mark_id = cursor.lastrowid
        conn.commit()

        cursor.execute(
            """
            SELECT
                m.id,
                m.student_id,
                st.full_name,
                m.subject_id,
                su.subject_name,
                m.mark,
                m.status
            FROM marks m
            JOIN students st ON st.student_id = m.student_id
            JOIN subjects su ON su.subject_id = m.subject_id
            WHERE m.id = %s
            """,
            (mark_id,),
        )
        created = cursor.fetchone()

    return _format_row(created)


@router.put("/{mark_id}")
def update_mark(mark_id: int, payload: MarkUpdate, conn=Depends(get_db)):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, student_id FROM marks WHERE id = %s",
            (mark_id,),
        )
        existing = cursor.fetchone()
        if not existing:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi điểm")

        cursor.execute(
            "UPDATE marks SET mark = %s, status = %s WHERE id = %s",
            (payload.mark, payload.status, mark_id),
        )

        if payload.full_name is not None:
            cursor.execute(
                "UPDATE students SET full_name = %s WHERE student_id = %s",
                (payload.full_name, existing["student_id"]),
            )

        conn.commit()

        cursor.execute(
            """
            SELECT
                m.id,
                m.student_id,
                st.full_name,
                m.subject_id,
                su.subject_name,
                m.mark,
                m.status
            FROM marks m
            JOIN students st ON st.student_id = m.student_id
            JOIN subjects su ON su.subject_id = m.subject_id
            WHERE m.id = %s
            """,
            (mark_id,),
        )
        updated = cursor.fetchone()

    return _format_row(updated)


@router.delete("/{mark_id}")
def delete_mark(mark_id: int, conn=Depends(get_db)):
    with conn.cursor() as cursor:
        cursor.execute("DELETE FROM marks WHERE id = %s", (mark_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi điểm")
        conn.commit()

    return {"message": "Đã xóa bản ghi điểm", "id": mark_id}
