# 05 — מדריך להדגמה חיה בכיתה

## שלב 1: פתיחה והקשר (דקה)
- לפתוח את המאגר: [IgalMichlin/DevOps-Project](https://github.com/IgalMichlin/DevOps-Project).
- להסביר בקצרה: "בניתי Books CRUD API ב-FastAPI ועטפתי אותו בתהליך DevOps מלא — מבדיקות אוטומטיות ואבטחה ועד מוכנות לפריסה ב-AWS EKS."

## שלב 2: הצגת הארכיטקטורה (דקה)
- לפתוח את `docs/02-architecture.md` ולהציג את תמונת הארכיטקטורה (`architecture.png`) ותרשים ה-Mermaid.

## שלב 3: הצגת ה-CI/CD והאבטחה (2 דקות)
- לפתוח את טאב **Actions** ב-GitHub ולהראות את הריצה האחרונה:
  1. `test-and-lint` (`ruff`, `mypy`, `pytest`).
  2. בניית ה-Docker image.
  3. סריקת האבטחה של **Trivy**.
  4. דחיפה אוטומטית ל-**GHCR**.

## שלב 4: הצגת הקוד והתשתית (2 דקות)
- לפתוח בקצרה:
  - `Dockerfile` — דגש על `python:3.12-slim` ומשתמש לא-root.
  - `k8s/deployment.yaml` — דגש על 2 רפליקות ובדיקות בריאות.
  - `terraform/main.tf` — דגש על VPC ו-EKS כקוד (IaC).
