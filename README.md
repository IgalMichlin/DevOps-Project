# Books CRUD API — DevOps Project

End-to-end DevOps portfolio project based on [yuval.guide](https://www.yuval.guide/project/project-top/):
a Python **FastAPI** CRUD API with a full **GitHub Actions** CI/CD pipeline, **Docker** containerization, security scanning (**Trivy**), **GHCR** image publishing, **Kubernetes** manifests, and **Terraform** for **AWS EKS**.

## Architecture

![Architecture Diagram](docs/architecture.jpg)

## Presentation Docs (Hebrew)
- [01 — סקירה כללית](docs/01-overview.md)
- [02 — ארכיטקטורה](docs/02-architecture.md)
- [03 — CI/CD ואבטחה](docs/03-pipeline-and-security.md)
- [04 — Kubernetes ו-Terraform](docs/04-k8s-and-terraform.md)
- [05 — מדריך להדגמה חיה](docs/05-live-demo-guide.md)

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
