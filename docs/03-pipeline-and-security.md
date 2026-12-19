# 03 — CI/CD, Docker, אבטחה ו-Registry

## 1. Docker (`Dockerfile`, `.dockerignore`, `docker-compose.yml`)
- **Multi-stage build:** שלב `builder` מתקין רק תלויות production (`requirements.txt`), ושלב `runtime` מעתיק רק את מה שנחוץ — תמונה קלה ונקייה יותר.
- מבוסס על `python:3.12-slim` לצמצום שטח התקיפה.
- משתמש לא-root מוצמד ל-`UID/GID 1000` (`appuser:appgroup`), תואם במדויק ל-`securityContext` של Kubernetes.
- כולל `HEALTHCHECK` מובנה (באמצעות Python stdlib, ללא התקנת `curl`) שבודק את `/healthz`.
- `docker-compose.yml` מאפשר הרצה מקומית בפקודה אחת (`docker compose up --build`) עם `read_only: true` ו-`no-new-privileges:true`.

## 2. GitHub Actions (`.github/workflows/ci.yml`)
- **Least Privilege:** הרשאות ברירת מחדל `contents: read` ברמת ה-workflow, והרשאת `packages: write` רק ב-job של הדחיפה ל-GHCR.
- **Concurrency:** ביטול אוטומטי של ריצות ישנות על אותו ענף (`cancel-in-progress: true`).
- מחולק לשני שלבים (Jobs):

### שלב א': `Lint, Type-check & Test`
- מתקין Python 3.12 ותלויות עם `cache: "pip"`.
- מריץ `ruff check app tests`, `mypy app`, ו-`pytest --cov=app --cov-report=term-missing`.

### שלב ב': `Build, Scan & Publish Image` (תלוי בהצלחת שלב א')
- בונה את ה-Docker image עם מטמון ל-GitHub Actions.
- מריץ **Trivy** (`aquasecurity/trivy-action`) לסריקת פגיעויות במערכת ההפעלה ובספריות Python וחוסם **`CRITICAL`** / **`HIGH`** שיש להן תיקון (`exit-code: "1"`, `ignore-unfixed: true`).
- ב-`push` ל-`main` בלבד: מתחבר ל-**GHCR** באמצעות `GITHUB_TOKEN` ודוחף את התגים `latest` ו-`github.sha`.
