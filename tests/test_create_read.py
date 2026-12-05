from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app import main as app_main

client = TestClient(app_main.app)


@pytest.fixture(autouse=True)
def clear_books() -> Iterator[None]:
    """Reset in-memory storage before each test."""
    app_main.books.clear()
    app_main.next_id = 1
    yield


def test_list_books_empty() -> None:
    res = client.get("/books")
    assert res.status_code == 200
    assert res.json() == []


def test_create_and_get_book() -> None:
    create_res = client.post("/books", json={"title": "Dune", "author": "Frank Herbert"})
    assert create_res.status_code == 201
    data = create_res.json()
    assert data["id"] == 1
    assert data["title"] == "Dune"

    get_res = client.get("/books/1")
    assert get_res.status_code == 200
    assert get_res.json() == data

    list_res = client.get("/books")
    assert list_res.status_code == 200
    assert len(list_res.json()) == 1


def test_get_missing_book_returns_404() -> None:
    res = client.get("/books/999")
    assert res.status_code == 404
