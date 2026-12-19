# 01 — סקירה כללית ומבנה המצגת

מאגר הפרויקט ב-GitHub: [IgalMichlin/DevOps-Project](https://github.com/IgalMichlin/DevOps-Project)

## מטרת הפרויקט
פרויקט DevOps מקצה לקצה שמדגים את כל מחזור החיים של אפליקציית **Books CRUD API** (בנויה ב-**FastAPI**) — מפיתוח ובדיקות, דרך אריזה מאובטחת ב-Docker וסריקת אבטחה ב-Trivy, ועד דחיפה ל-Registry בענן ופריסה ל-Kubernetes על גבי תשתית **AWS EKS** המוגדרת כקוד (**Terraform**).

## תוכן העניינים של חבילת המצגת
1. [01-overview.md](01-overview.md) — סקירה כללית ומבנה הפרויקט (הקובץ הנוכחי)
2. [02-architecture.md](02-architecture.md) — ארכיטקטורה מובנית (תרשים Mermaid + תמונת ארכיטקטורה)
3. [03-pipeline-and-security.md](03-pipeline-and-security.md) — CI/CD ב-GitHub Actions, Docker, Trivy ו-GHCR
4. [04-k8s-and-terraform.md](04-k8s-and-terraform.md) — פריסה ל-Kubernetes ותשתית AWS EKS ב-Terraform
5. [05-live-demo-guide.md](05-live-demo-guide.md) — צ'ק-ליסט ודגשים להדגמה חיה בכיתה

## מבנה תיקיות הפרויקט
```text
DevOps-Project/
├── app/                     # קוד ה-FastAPI (Books CRUD API)
├── tests/                   # בדיקות יחידה (pytest)
├── Dockerfile               # בניית Image מאובטח (python:3.12-slim, לא-root)
├── .dockerignore            # סינון קבצים מיותרים מה-Image
├── .github/workflows/ci.yml # צינור CI/CD מלא כולל Trivy ו-GHCR
├── k8s/                     # קבצי Kubernetes (Deployment + Service)
├── terraform/               # קבצי IaC להקמת VPC ואשכול AWS EKS
└── docs/                    # חומרי המצגת והארכיטקטורה בעברית
```
