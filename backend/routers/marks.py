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
    subject_id: int
    mark: float = Field(..., ge=0.0, le=10.0)
    status: Literal["Cấm thi", ""] = ""
    full_name: str | None = Field(default=None, min_length=1, max_length=255)
    last_updated_by: str | None = Field(default=None, max_length=50)

    @field_validator("student_id")
    @classmethod
    def clean_student_id(cls, value: str) -> str:
        cleaned = value.strip().upper()
        if not cleaned:
            raise ValueError("Mã sinh viên không được để trống")
        return cleaned

    @field_validator("full_name", "last_updated_by")
    @classmethod
    def clean_optional(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        return cleaned or None


class MarkUpdate(BaseModel):
    mark: float = Field(..., ge=0.0, le=10.0)
    status: Literal["Cấm thi", ""] = ""
    full_name: str | None = Field(default=None, min_length=1, max_length=255)
    last_updated_by: str | None = Field(default=None, max_length=50)

    @field_validator("full_name", "last_updated_by")
    @classmethod
    def clean_optional(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        return cleaned or None


_SELECT_MARK_SQL = """
    SELECT
        m.id,
        m.student_id,
        st.full_name,
        m.subject_id,
        su.subject_name,
        m.mark,
        m.status,
        COALESCE(m.last_updated_by, '') AS last_updated_by
    FROM marks m
    JOIN students st ON st.student_id = m.student_id
    JOIN subjects su ON su.subject_id = m.subject_id
"""


def _format_row(row: dict) -> dict:
    row["id"] = int(row["id"])
    row["subject_id"] = int(row["subject_id"])
    row["mark"] = float(row["mark"])
    row["status"] = row.get("status") or ""
    row["last_updated_by"] = row.get("last_updated_by") or ""
    return row


def _check_lecturer_permission(cursor, username: str | None, subject_id: int) -> None:
    """Nếu người thao tác là Giảng viên, chỉ cho phép nhập/sửa điểm môn đã được phân công."""
    if not username:
        return
    cursor.execute("SELECT role FROM accounts WHERE username = %s", (username,))
    acc = cursor.fetchone()
    if not acc or str(acc.get("role", "")).strip().lower() == "admin":
        return
    cursor.execute(
        "SELECT 1 FROM lecturer_subjects WHERE username = %s AND subject_id = %s",
        (username, subject_id),
    )
    if not cursor.fetchone():
        raise HTTPException(
            status_code=403,
            detail="Giảng viên chưa được phân công phụ trách môn học này",
        )


@router.get("")
def list_marks(
    q: str | None = Query(
        default=None, description="Tìm theo mã SV, họ tên, mã môn hoặc tên môn"
    ),
    subject_id: int | None = Query(default=None, description="Lọc theo mã môn học"),
    username: str | None = Query(
        default=None, description="Lọc điểm theo các môn được phân công cho giảng viên"
    ),
    conn=Depends(get_db),
):
    sql = _SELECT_MARK_SQL
    params: list = []
    uname = (username or "").strip()

    with conn.cursor() as cursor:
        if uname:
            cursor.execute("SELECT role FROM accounts WHERE username = %s", (uname,))
            acc = cursor.fetchone()
            if acc and str(acc.get("role", "")).strip().lower() != "admin":
                sql += " JOIN lecturer_subjects ls ON ls.subject_id = m.subject_id AND ls.username = %s"
                params.append(uname)

        sql += " WHERE 1 = 1"

        if q and q.strip():
            keyword = f"%{q.strip()}%"
            sql += (
                " AND (m.student_id LIKE %s OR st.full_name LIKE %s"
                " OR CAST(m.subject_id AS CHAR) LIKE %s OR su.subject_name LIKE %s)"
            )
            params.extend([keyword, keyword, keyword, keyword])

        if subject_id is not None:
            sql += " AND m.subject_id = %s"
            params.append(subject_id)

        sql += " ORDER BY m.id ASC"
        cursor.execute(sql, tuple(params))
        rows = cursor.fetchall()

    return [_format_row(row) for row in rows]


@router.post("", status_code=201)
def create_mark(payload: MarkCreate, conn=Depends(get_db)):
    mark_val = round(payload.mark, 1)
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT subject_id FROM subjects WHERE subject_id = %s",
            (payload.subject_id,),
        )
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Không tìm thấy môn học")

        _check_lecturer_permission(cursor, payload.last_updated_by, payload.subject_id)

        cursor.execute(
            "SELECT student_id FROM students WHERE student_id = %s",
            (payload.student_id,),
        )
        if not cursor.fetchone():
            if payload.full_name:
                cursor.execute(
                    "INSERT INTO students (student_id, full_name) VALUES (%s, %s)",
                    (payload.student_id, payload.full_name),
                )
            else:
                raise HTTPException(
                    status_code=404, detail="Không tìm thấy sinh viên trong hệ thống"
                )

        cursor.execute(
            "SELECT id FROM marks WHERE student_id = %s AND subject_id = %s",
            (payload.student_id, payload.subject_id),
        )
        if cursor.fetchone():
            raise HTTPException(
                status_code=409,
                detail="Sinh viên đã có điểm cho môn học này",
            )

        cursor.execute(
            """
            INSERT INTO marks (student_id, subject_id, mark, status, last_updated_by)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                payload.student_id,
                payload.subject_id,
                mark_val,
                payload.status,
                payload.last_updated_by,
            ),
        )
        mark_id = cursor.lastrowid
        conn.commit()

        cursor.execute(_SELECT_MARK_SQL + " WHERE m.id = %s", (mark_id,))
        created = cursor.fetchone()

    return _format_row(created)


@router.put("/{mark_id}")
def update_mark(mark_id: int, payload: MarkUpdate, conn=Depends(get_db)):
    mark_val = round(payload.mark, 1)
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, student_id, subject_id FROM marks WHERE id = %s",
            (mark_id,),
        )
        existing = cursor.fetchone()
        if not existing:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi điểm")

        _check_lecturer_permission(cursor, payload.last_updated_by, int(existing["subject_id"]))

        cursor.execute(
            """
            UPDATE marks
            SET mark = %s, status = %s, last_updated_by = COALESCE(%s, last_updated_by)
            WHERE id = %s
            """,
            (mark_val, payload.status, payload.last_updated_by, mark_id),
        )

        if payload.full_name is not None:
            cursor.execute(
                "UPDATE students SET full_name = %s WHERE student_id = %s",
                (payload.full_name, existing["student_id"]),
            )

        conn.commit()

        cursor.execute(_SELECT_MARK_SQL + " WHERE m.id = %s", (mark_id,))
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
