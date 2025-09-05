FROM python:3.12-slim
LABEL authors="Buddhima Zoysa"

WORKDIR /app

# uv binary
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# uv/container tweaks + make src importable
ENV UV_LINK_MODE=copy \
    UV_COMPILE_BYTECODE=1 \
    UV_PYTHON_DOWNLOADS=never \
    UV_PYTHON=python3.12 \
    PYTHONPATH=/app/src

# Lock/config first for cache
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev

# Copy source with src-layout
COPY src ./src

EXPOSE 8000

# Run inside the project's env
CMD ["uv", "run", "--locked", "uvicorn", "agent:app", "--host", "0.0.0.0", "--port", "8000"]
