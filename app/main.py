from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Books CRUD API",
    description="DevOps Portfolio Project — CRUD API from Push to Production",
    version="0.1.0",
)


class BookCreate(BaseModel):
    """Payload for creating a new book."""

    title: str = Field(..., min_length=1, max_length=200)
    author: str = Field(..., min_length=1, max_length=120)


class BookUpdate(BaseModel):
    """Payload for updating an existing book."""

    title: str | None = Field(default=None, min_length=1, max_length=200)
    author: str | None = Field(default=None, min_length=1, max_length=120)


class Book(BaseModel):
    """Stored book representation."""

    id: int
    title: str
    author: str


books: dict[int, Book] = {}
next_id: int = 1


@app.get("/health")
@app.get("/healthz")
def health() -> dict[str, str]:
    """Liveness and readiness health check endpoint."""
    return {"status": "ok"}


@app.get("/books", response_model=list[Book])
def list_books() -> list[Book]:
    """Return all books currently stored in memory."""
    return list(books.values())


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int) -> Book:
    """Return a single book by ID or raise 404."""
    book = books.get(book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book


@app.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(payload: BookCreate) -> Book:
    """Create a new book and return it with an assigned ID."""
    global next_id
    book = Book(id=next_id, title=payload.title, author=payload.author)
    books[next_id] = book
    next_id += 1
    return book


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, payload: BookUpdate) -> Book:
    """Update an existing book's fields or raise 404."""
    existing = books.get(book_id)
    if existing is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    updated = Book(
        id=existing.id,
        title=payload.title if payload.title is not None else existing.title,
        author=payload.author if payload.author is not None else existing.author,
    )
    books[book_id] = updated
    return updated


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int) -> Response:
    """Delete a book by ID or raise 404."""
    if book_id not in books:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    del books[book_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)
