FROM python:3.12-slim

WORKDIR /code

COPY pyproject.toml ./
RUN pip install --no-cache-dir \
    "fastapi>=0.115" "uvicorn[standard]>=0.32" "sqlalchemy>=2.0" \
    "alembic>=1.14" "psycopg[binary]>=3.2" "pydantic-settings>=2.6" "pydantic[email]>=2.9" "python-multipart>=0.0.20"

COPY . .

EXPOSE 8000
# --fill добавляет недостающие записи и заполняет пустые поля (новые переводы),
# но не может изменить непустое значение — безопасно при каждом старте.
CMD ["sh", "-c", "alembic upgrade head && python -m app.seed --fill && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"]
