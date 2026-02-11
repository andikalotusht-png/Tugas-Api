from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Book Service")

# Model data buku
class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

# In-memory storage
books_db: List[Book] = []

# GET: ambil semua buku
@app.get("/books", response_model=List[Book])
def get_books():
    return books_db

# GET: ambil buku berdasarkan id
@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    for book in books_db:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

# POST: tambah buku baru
@app.post("/books", response_model=Book)
def create_book(book: Book):
    for b in books_db:
        if b.id == book.id:
            raise HTTPException(status_code=400, detail="Book ID already exists")

    books_db.append(book)
    return book