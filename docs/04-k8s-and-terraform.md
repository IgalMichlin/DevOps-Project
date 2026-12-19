# 04 — Kubernetes ותשתית AWS EKS ב-Terraform

## 1. קבצי Kubernetes (`k8s/`)
כל המשאבים מאורגנים דרך **`kustomization.yaml`**, כך שהפריסה כולה מתבצעת בפקודה אחת: `kubectl apply -k k8s/` (או `make k8s-apply`).

- **`k8s/deployment.yaml`**
  - מריץ 2 רפליקות של `books-api` עם אסטרטגיית **`RollingUpdate`** (`maxUnavailable: 0`, `maxSurge: 1`) לפריסה ללא השבתה (Zero-Downtime).
  - אבטחה קשיחה (`securityContext`): `runAsNonRoot: true`, `runAsUser: 1000`, `runAsGroup: 1000`, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, ו-`capabilities.drop: ["ALL"]`.
  - מגבלות משאבים (`100m`/`128Mi` עד `500m`/`256Mi`) ובדיקות בריאות (`livenessProbe` ל-`/healthz`, `readinessProbe` ל-`/health`).
- **`k8s/service.yaml`**
  - מסוג `LoadBalancer`, מפנה תעבורה מפורט `80` לפורט `8000` בקונטיינר.
- **`k8s/hpa.yaml`**
  - **HorizontalPodAutoscaler** שמגדיל אוטומטית מ-2 עד 5 רפליקות כאשר ניצול ה-CPU חוצה 70%.

## 2. תשתית כקוד — Terraform (`terraform/`)
- **`providers.tf`** — מגדיר את גרסת Terraform ואת ספק AWS (`hashicorp/aws`).
- **`variables.tf`** — משתנים ל-Region (`eu-central-1`) ולשם האשכול (`books-api-eks`).
- **`terraform.tfvars.example`** — קובץ דוגמה נקי למשתני סביבה (קבצי `*.tfvars` ו-`*.tfstate` מוגנים ב-`.gitignore`).
- **`main.tf`** — רשת **VPC** (`10.0.0.0/16`) עם `public`/`private subnets` ואשכול **AWS EKS** (גרסה `1.30`) עם Node Group מסוג `t3.small`.
- **`outputs.tf`** — מציג את `cluster_name` ואת `cluster_endpoint`.
