# This dockerfile requires usage of the .dockerignore!

# Stage 1: build stage to avoid storing unnecessary files in the final image
FROM python:3.12.3-bookworm AS builder

ARG POETRY_VERSION=1.8.3
ARG PIPX_VERSION=1.5.0

RUN python3 -m pip install --no-cache-dir pipx==${PIPX_VERSION} \
    && pipx install poetry==${POETRY_VERSION}

ENV PATH=/root/.local/bin:$PATH \
    POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_IN_PROJECT=1 \
    POETRY_VIRTUALENVS_CREATE=1 \
    POETRY_CACHE_DIR=/tmp/poetry_cache

WORKDIR /app

COPY pyproject.toml poetry.lock ./

RUN poetry install --without dev --no-root \
    && rm -rf $POETRY_CACHE_DIR

# Stage 2: build final image
FROM python:3.12.3-slim-bookworm AS final

RUN apt-get update && apt-get install -y libpq-dev \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

COPY --from=builder /app/.venv /app/.venv

COPY src/ /app

COPY --chmod=744 docker/docker-entrypoint.sh /docker-entrypoint.sh

ENTRYPOINT ["/docker-entrypoint.sh"]