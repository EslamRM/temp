# Missing Platform Backend

FastAPI backend for Missing Platform.

## Development

```bash
cp .env.example .env
docker compose up --build -d
docker compose exec app alembic upgrade head
```
