# 03 — CI/CD, Docker, אבטחה ו-Registry

## 1. Docker (`Dockerfile` ו-`.dockerignore`)
- מבוסס על `python:3.12-slim` להקטנת נפח ה-image וצמצום שטח התקיפה.
- מתקין רק את תלויות ה-production (`requirements.txt`), ללא כלי בדיקות ופיתוח.
- מריץ את השירות תחת משתמש לא-root (`appuser`) כ-best practice.
- חושף פורט `8000` עם `uvicorn app.main:app --host 0.0.0.0 --port 8000`.

## 2. GitHub Actions (`.github/workflows/ci.yml`)
מופעל אוטומטית בכל `push` או `pull request` לענף `main` ומחולק לשני שלבים (Jobs):

### שלב א': `test-and-lint`
- מתקין את Python 3.12 ותלויות הפרויקט עם `cache: "pip"`.
- מריץ `ruff check app tests` לבדיקת סגנון ושגיאות קוד.
- מריץ `mypy app` לבדיקת טיפוסים סטטית.
- מריץ `pytest --cov=app --cov-report=term-missing` עם דוח כיסוי בדיקות.

### שלב ב': `docker-build` (תלוי בהצלחת שלב א')
- בונה את ה-Docker image עם מטמון (cache) ל-GitHub Actions.
- מריץ **Trivy** (`aquasecurity/trivy-action`) לסריקת פגיעויות במערכת ההפעלה ובספריות Python.
  - מדווח ומכשיל (`exit-code: "1"`) רק על פגיעויות **`CRITICAL`** ו-**`HIGH`** שיש להן תיקון (`ignore-unfixed: true`).
- אם זה `push` לענף `main` והסריקה עברה בהצלחה:
  - מתחבר אוטומטית ל-**GitHub Container Registry (GHCR)** באמצעות `GITHUB_TOKEN`.
  - דוחף שני תגים: `latest` ותג גרסה ייחודי לפי `github.sha`.
