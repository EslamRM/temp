# Exim Backend

Backend scaffold for **Exim Platform**.

## Structure
- core/: Core module (Users, Auth, Logs, Shared)
- services/missing/: Missing persons service

## Development
```bash
cp .env.example .env
docker compose up --build -d
docker compose exec app alembic upgrade head
```
