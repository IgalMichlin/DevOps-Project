# 04 — Kubernetes ותשתית AWS EKS ב-Terraform

## 1. קבצי Kubernetes (`k8s/`)
- **`k8s/deployment.yaml`**
  - מריץ 2 רפליקות של `books-api` (`ghcr.io/igalmichlin/devops-project:latest`).
  - מאכוף הרצה לא-root (`runAsNonRoot: true`, `runAsUser: 1000`).
  - מגדיר משאבים: `requests` (`100m` CPU, `128Mi` RAM) ו-`limits` (`500m` CPU, `256Mi` RAM).
  - כולל בדיקות בריאות: `livenessProbe` ל-`/healthz` ו-`readinessProbe` ל-`/health`.
- **`k8s/service.yaml`**
  - מסוג `LoadBalancer`, מפנה תעבורה מפורט `80` אל פורט `8000` בקונטיינר.

## 2. תשתית כקוד — Terraform (`terraform/`)
- **`providers.tf`** — מגדיר את גרסת Terraform ואת ספק AWS (`hashicorp/aws`).
- **`variables.tf`** — משתנים ל-Region (`eu-central-1`) ולשם האשכול (`books-api-eks`).
- **`main.tf`** —
  - יוצר רשת **VPC** (`10.0.0.0/16`) עם `public` ו-`private subnets` ותגיות מתאימות ל-Load Balancer.
  - מקים אשכול **AWS EKS** מנוהל (גרסה `1.30`) עם Node Group מסוג `t3.small` (מינימום 1, מקסימום 2).
- **`outputs.tf`** — מציג בסיום ההרצה את `cluster_name` ואת `cluster_endpoint`.
