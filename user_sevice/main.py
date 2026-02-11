from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="User Service")

# Model data user
class User(BaseModel):
    id: int
    username: str
    email: str

# In-memory storage
users_db: List[User] = []

# GET: ambil semua user
@app.get("/users", response_model=List[User])
def get_users():
    return users_db

# GET: ambil user berdasarkan id
@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

# POST: tambah user baru
@app.post("/users", response_model=User)
def create_user(user: User):
    for u in users_db:
        if u.id == user.id:
            raise HTTPException(status_code=400, detail="User ID already exists")

    users_db.append(user)
    return user