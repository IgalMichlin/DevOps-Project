# סיכום למצגת — פרויקט DevOps (Books CRUD API)

מאגר GitHub: [IgalMichlin/DevOps-Project](https://github.com/IgalMichlin/DevOps-Project)

---

## 1. מטרת הפרויקט
פרויקט DevOps מקצה לקצה שמציג את כל מחזור החיים של אפליקציה מודרנית בענן:
פיתוח API → בדיקות ואיכות קוד → אריזה בקונטיינר → סריקת אבטחה → דחיפה ל-Registry → פריסה ל-Kubernetes על גבי תשתית AWS מנוהלת כקוד (IaC).

---

## 2. ארכיטקטורה וזרימת עבודה (Pipeline)
```text
Push / PR ל-main
   │
   ▼
GitHub Actions: test-and-lint
   ├── ruff (Linter)
   ├── mypy (Type checking)
   └── pytest --cov=app (Unit Tests + Coverage)
   │
   ▼
GitHub Actions: docker-build
   ├── בניית Docker Image (python:3.12-slim, לא-root)
   ├── Trivy (סריקת אבטחה - חוסם CRITICAL / HIGH)
   └── דחיפה אוטומטית ל-GHCR (רק ב-push ל-main)
   │
   ▼
Kubernetes (k8s/) על גבי AWS EKS (terraform/)
```

---

## 3. מה נבנה בכל שכבה (נקודות להצגה)

### א. האפליקציה והבדיקות (`app/`, `tests/`)
- שירות **Books CRUD API** מבוסס **FastAPI** ב-Python.
- Endpoints: `/health`, `/healthz`, ופעולות CRUD מלאות על `/books`.
- בדיקות אוטומטיות עם `pytest` וכיסוי קוד, בדיקת סגנון ב-`ruff` ובדיקת טיפוסים ב-`mypy`.

### ב. קונטיינריזציה (`Dockerfile`, `.dockerignore`)
- מבוסס על `python:3.12-slim` להקטנת גודל ה-image וצמצום שטח התקיפה.
- מתקין רק תלויות production (`requirements.txt`).
- רץ תחת משתמש לא-root (`appuser`) כ-best practice של אבטחה.

### ג. CI/CD ואבטחה (`.github/workflows/ci.yml`)
- רץ אוטומטית בכל `push` או `pull request` לענף `main`.
- משלב **Trivy** לסריקת פגיעויות אבטחה (CVEs) במערכת ההפעלה ובספריות Python; אם נמצאה פגיעות `CRITICAL` או `HIGH` עם תיקון — ה-pipeline נכשל.
- דוחף אוטומטית את ה-image ל-**GitHub Container Registry (GHCR)** עם תג `latest` וגם תג לפי `github.sha`.

### ד. Kubernetes (`k8s/`)
- `deployment.yaml` — מריץ 2 רפליקות של `books-api` תחת משתמש לא-root (`1000`), עם מגבלות `cpu`/`memory` ובדיקות בריאות (`livenessProbe` ל-`/healthz`, `readinessProbe` ל-`/health`).
- `service.yaml` — מסוג `LoadBalancer`, ממפה פורט `80` לפורט `8000` בקונטיינר.

### ה. תשתית כקוד — Infrastructure as Code (`terraform/`)
- מגדיר את תשתית **AWS** בצורה ניתנת לשחזור:
  - רשת **VPC** עם `public` ו-`private subnets` (`main.tf`).
  - אשכול **AWS EKS** מנוהל עם Node Group מסוג `t3.small`.
  - קובצי `providers.tf`, `variables.tf` ו-`outputs.tf`.

---

## 4. מה להדגים בלייב בכיתה
1. לפתוח את [IgalMichlin/DevOps-Project](https://github.com/IgalMichlin/DevOps-Project) ולהראות את מבנה התיקיות.
2. לעבור לטאב **Actions** ולהראות את הריצה האוטומטית של `test-and-lint`, בניית ה-Docker image וסריקת **Trivy**.
3. לפתוח בקצרה את `Dockerfile`, `ci.yml`, `k8s/deployment.yaml` ו-`terraform/main.tf` ולהסביר את התפקיד של כל אחד.
