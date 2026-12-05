# Books CRUD API — DevOps Project

End-to-end DevOps portfolio project based on [yuval.guide](https://www.yuval.guide/project/project-top/):
a Python **FastAPI** CRUD API with a full **GitHub Actions** CI/CD pipeline, **Docker** containerization, security scanning, and deployment to **AWS EKS**.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/health`, `/healthz` | Health check |
| `GET` | `/books` | List all books |
| `GET` | `/books/{id}` | Get a book by ID |
| `POST` | `/books` | Create a new book |
| `PUT` | `/books/{id}` | Update an existing book |
| `DELETE` | `/books/{id}` | Delete a book |

## Local Setup

```bash
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload
```

Run tests:
```bash
pytest --cov=app
```
