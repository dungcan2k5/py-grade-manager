from fastapi import FastAPI

from routers import assignments, auth, marks, students, subjects

app = FastAPI(title="EMS - API Quản Lý Điểm Thi")

app.include_router(auth.router)
app.include_router(auth.accounts_router)
app.include_router(students.router)
app.include_router(subjects.router)
app.include_router(assignments.router)
app.include_router(marks.router)


@app.get("/api/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
