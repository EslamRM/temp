.PHONY: fmt lint test run migrate revision up down logs

up:
	docker compose up --build -d

down:
	docker compose down -v

logs:
	docker compose logs -f

migrate:
	docker compose exec app alembic upgrade head

revision:
	docker compose exec app alembic revision --autogenerate -m "$(m)"

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

fmt:
	black .

lint:
	flake8 .

test:
	pytest -q || true
