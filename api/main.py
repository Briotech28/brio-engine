import os

import psycopg
from fastapi import FastAPI, Response, status


app = FastAPI(
    title="BRIO Social Growth Engine",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "brio-api",
    }


@app.get("/ready")
def ready(response: Response):
    try:
        with psycopg.connect(
            host=os.getenv("POSTGRES_HOST", "postgres"),
            port=int(os.getenv("POSTGRES_PORT", "5432")),
            dbname=os.environ["POSTGRES_DB"],
            user=os.environ["POSTGRES_USER"],
            password=os.environ["POSTGRES_PASSWORD"],
            connect_timeout=3,
        ) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
                cur.fetchone()

        return {
            "status": "ready",
            "service": "brio-api",
            "database": "reachable",
        }

    except Exception:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE

        return {
            "status": "not_ready",
            "service": "brio-api",
            "database": "unreachable",
        }
