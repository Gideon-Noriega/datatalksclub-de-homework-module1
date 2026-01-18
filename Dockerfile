FROM ghcr.io/astral-sh/uv:python3.11-bookworm-slim

WORKDIR /app

COPY pyproject.toml .
RUN uv sync

COPY src/solve.py .
COPY data/green_tripdata_2025-11.parquet .
COPY data/taxi_zone_lookup.csv .

CMD ["uv", "run", "solve.py"]
