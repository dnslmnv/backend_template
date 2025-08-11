FROM python:3.12.3

WORKDIR /app

RUN pip install poetry

RUN poetry config virtualenvs.create false

COPY pyproject.toml poetry.lock ./

RUN poetry install --no-interaction --no-ansi --only main --no-root

COPY . .

CMD ["sh", "-c", "alembic upgrade head && poetry run python src/main.py"]