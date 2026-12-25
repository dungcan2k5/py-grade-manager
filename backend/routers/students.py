import pymysql
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field, field_validator

from database import get_db

router = APIRouter(prefix="/api/students", tags=["Students"])


class StudentCreate(BaseModel):
    student_id: str = Field(..., min_length=1, max_length=8)
    full_name: str = Field(..., min_length=1, max_length=255)

    @field_validator("student_id")
    @classmethod
    def clean_student_id(cls, value: str) -> str:
        cleaned = value.strip().upper()
        if not cleaned:
            raise ValueError("Mã sinh viên không được để trống")
        return cleaned

    @field_validator("full_name")
    @classmethod
    def clean_full_name(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Họ và tên không được để trống")
        return cleaned


class StudentUpdate(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=255)

    @field_validator("full_name")
    @classmethod
    def clean_full_name(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Họ và tên không được để trống")
        return cleaned


@router.get("")
def list_students(conn=Depends(get_db)):
    sql = """
        SELECT
            st.student_id,
            st.full_name,
            COUNT(m.id) AS mark_count
        FROM students st
        LEFT JOIN marks m ON m.student_id = st.student_id
        GROUP BY st.student_id, st.full_name
        ORDER BY st.student_id ASC
    """
    with conn.cursor() as cursor:
        cursor.execute(sql)
        rows = cursor.fetchall()
    for row in rows:
        row["mark_count"] = int(row["mark_count"])
    return rows


@router.post("", status_code=201)
def create_student(payload: StudentCreate, conn=Depends(get_db)):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT student_id FROM students WHERE student_id = %s",
            (payload.student_id,),
        )
        if cursor.fetchone():
            raise HTTPException(
                status_code=409,
                detail=f"Mã sinh viên {payload.student_id} đã tồn tại",
            )
        cursor.execute(
            "INSERT INTO students (student_id, full_name) VALUES (%s, %s)",
            (payload.student_id, payload.full_name),
        )
        conn.commit()
    return {
        "student_id": payload.student_id,
        "full_name": payload.full_name,
        "mark_count": 0,
    }


@router.put("/{student_id}")
def update_student(student_id: str, payload: StudentUpdate, conn=Depends(get_db)):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT student_id FROM students WHERE student_id = %s",
            (student_id,),
        )
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên")

        cursor.execute(
            "UPDATE students SET full_name = %s WHERE student_id = %s",
            (payload.full_name, student_id),
        )
        conn.commit()

        cursor.execute(
            """
            SELECT st.student_id, st.full_name, COUNT(m.id) AS mark_count
            FROM students st
            LEFT JOIN marks m ON m.student_id = st.student_id
            WHERE st.student_id = %s
            GROUP BY st.student_id, st.full_name
            """,
            (student_id,),
        )
        updated = cursor.fetchone()
    updated["mark_count"] = int(updated["mark_count"])
    return updated


@router.delete("/{student_id}")
def delete_student(student_id: str, conn=Depends(get_db)):
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM students WHERE student_id = %s",
                (student_id,),
            )
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên")
            conn.commit()
    except pymysql.err.IntegrityError as exc:
        conn.rollback()
        raise HTTPException(
            status_code=409,
            detail="Không thể xóa sinh viên đang có bản ghi điểm thi",
        ) from exc

    return {"message": "Đã xóa sinh viên", "student_id": student_id}
