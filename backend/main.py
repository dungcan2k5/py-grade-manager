from fastapi import FastAPI
from routers import auth, marks

app = FastAPI()

app.include_router(auth.router)
app.include_router(marks.router)
