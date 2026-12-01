FROM python:3.13.11-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

WORKDIR /code
ENV PATH="/code/.venv/bin:$PATH"

COPY pipeline/pyproject.toml pipeline/.python-version pipeline/uv.lock ./
RUN uv sync --locked --no-install-project

COPY defi/ingest_data_defi.py .

ENTRYPOINT ["python", "ingest_data_defi.py"]