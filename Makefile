.PHONY: install lint typecheck test check docker-build docker-up docker-down k8s-apply k8s-diff tf-init tf-plan

install:
	pip install -r requirements.txt -r requirements-dev.txt

lint:
	ruff check app tests

typecheck:
	mypy app

test:
	pytest --cov=app --cov-report=term-missing

check: lint typecheck test

docker-build:
	docker build -t books-api:latest .

docker-up:
	docker compose up --build

docker-down:
	docker compose down

k8s-apply:
	kubectl apply -k k8s/

k8s-diff:
	kubectl diff -k k8s/

tf-init:
	terraform -chdir=terraform init

tf-plan:
	terraform -chdir=terraform plan
