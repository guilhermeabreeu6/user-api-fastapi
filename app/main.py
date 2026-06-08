from fastapi import FastAPI

from app.schemas import UserCreate
from app.services import create_user, get_users

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/users")
def create(user: UserCreate):
    return create_user(
        user.name,
        user.email
    )


@app.get("/users")
def list_users():
    return get_users()