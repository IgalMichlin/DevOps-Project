# Books CRUD API — DevOps Project

[![CI](https://github.com/IgalMichlin/DevOps-Project/actions/workflows/ci.yml/badge.svg)](https://github.com/IgalMichlin/DevOps-Project/actions/workflows/ci.yml)

End-to-end DevOps portfolio project based on [yuval.guide](https://www.yuval.guide/project/project-top/):
a Python **FastAPI** CRUD API with a hardened **Docker** multi-stage build, **GitHub Actions** CI/CD pipeline, **Trivy** vulnerability scanning, **GHCR** publishing, **Kubernetes** manifests (with **HPA** & **Kustomize**), and **Terraform** for **AWS EKS**.

## Architecture

![Architecture Diagram](docs/architecture.jpg)

## Presentation Docs (Hebrew)
- [01 — סקירה כללית](docs/01-overview.md)
- [02 — ארכיטקטורה](docs/02-architecture.md)
- [03 — CI/CD ואבטחה](docs/03-pipeline-and-security.md)
- [04 — Kubernetes ו-Terraform](docs/04-k8s-and-terraform.md)
- [05 — מדריך להדגמה חיה](docs/05-live-demo-guide.md)

## Quick Start

Run locally with Docker Compose:
```bash
docker compose up --build
```

Or using `Makefile`:
```bash
make install   # Install runtime + dev dependencies
make check     # Run ruff, mypy, and pytest with coverage
make docker-up # Build and run container on http://localhost:8000
make k8s-apply # Deploy Deployment, Service, and HPA via Kustomize
make tf-plan   # Preview AWS EKS infrastructure changes
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/health`, `/healthz` | Liveness & readiness health check |
| `GET` | `/books` | List all books |
| `GET` | `/books/{id}` | Get a book by ID |
| `POST` | `/books` | Create a new book |
| `PUT` | `/books/{id}` | Update an existing book |
| `DELETE` | `/books/{id}` | Delete a book |
