# 02 — ארכיטקטורת הפרויקט

## תמונת ארכיטקטורה
![ארכיטקטורת פרויקט DevOps](architecture.jpg)

## תרשים זרימה מובנה (Mermaid)
```mermaid
flowchart LR
    Dev["מפתח / Push ל-main"] --> GH["GitHub Repository"]
    GH --> CI["GitHub Actions: test-and-lint\n(Ruff · Mypy · Pytest)"]
    CI --> Build["Docker Build\n(python:3.12-slim, non-root)"]
    Build --> Trivy["Trivy Security Scan\n(חוסם CRITICAL / HIGH)"]
    Trivy --> GHCR["GHCR Registry\nghcr.io/igalmichlin/devops-project"]
    GHCR --> EKS["AWS EKS Cluster\n(Terraform + VPC)"]
    EKS --> K8s["Kubernetes Service (LoadBalancer)\n→ 2x Pods (books-api)"]
```

## עקרונות תכנון מרכזיים
- **אבטחה כחלק מה-pipeline (Shift-Left Security):** קוד נבדק אוטומטית, קונטיינר רץ תחת משתמש לא-root (`appuser` / UID `1000`), ו-Trivy חוסם פגיעויות חמורות לפני שה-image מגיע ל-Registry.
- **תשתית ניתנת לשחזור (IaC):** כל תשתית AWS (VPC, Subnets, EKS) מוגדרת בקוד בתיקיית `terraform/`.
- **זמינות גבוהה (High Availability):** פריסה של 2 רפליקות עם `livenessProbe` ו-`readinessProbe` ומגבלות משאבים (`cpu`/`memory`).
