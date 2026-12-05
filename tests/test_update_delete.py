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


def test_health_endpoints() -> None:
    for path in ("/health", "/healthz"):
        res = client.get(path)
        assert res.status_code == 200
        assert res.json() == {"status": "ok"}


def test_update_book() -> None:
    created = client.post("/books", json={"title": "Dune", "author": "Frank Herbert"}).json()
    book_id = created["id"]

    update_res = client.put(f"/books/{book_id}", json={"title": "Dune Messiah"})
    assert update_res.status_code == 200
    assert update_res.json()["title"] == "Dune Messiah"
    assert update_res.json()["author"] == "Frank Herbert"


def test_update_missing_book_returns_404() -> None:
    res = client.put("/books/999", json={"title": "Ghost"})
    assert res.status_code == 404


def test_delete_book() -> None:
    created = client.post("/books", json={"title": "The Phoenix Project", "author": "Gene Kim"}).json()
    book_id = created["id"]

    del_res = client.delete(f"/books/{book_id}")
    assert del_res.status_code == 204

    get_res = client.get(f"/books/{book_id}")
    assert get_res.status_code == 404


def test_delete_missing_book_returns_404() -> None:
    res = client.delete("/books/999")
    assert res.status_code == 404
