from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

# =========================
# LOAD ENV
# =========================
load_dotenv()

API_KEY = os.getenv("API_KEY")

DB_PASSWORD = os.getenv("DB_PASSWORD")

# =========================
# FASTAPI
# =========================
app = FastAPI()

# =========================
# DATABASE
# =========================
engine = create_engine(
    f"mysql+pymysql://root:{DB_PASSWORD}@db:3306/mi_db"
)

# =========================
# MODEL
# =========================
class Telemetry(BaseModel):

    altitud: float
    temperatura: float
    presion: float

# =========================
# HOME
# =========================
@app.get("/")
def home():

    return {
        "status": "OK"
    }

# =========================
# INSERT DATA
# =========================
@app.post("/insert")
def insert(
    data: Telemetry,
    x_api_key: str = Header(None)
):

    if x_api_key != API_KEY:

        raise HTTPException(
            status_code=403,
            detail="Invalid API key"
        )

    with engine.begin() as conn:

        conn.execute(text("""
            INSERT INTO cansat
            (
                altitud,
                temperatura,
                presion
            )
            VALUES
            (
                :a,
                :t,
                :p
            )
        """), {
            "a": data.altitud,
            "t": data.temperatura,
            "p": data.presion
        })

    return {
        "status": "ok"
    }

# =========================
# GET DATA
# =========================
@app.get("/datos")
def datos(
    x_api_key: str = Header(None)
):

    if x_api_key != API_KEY:

        raise HTTPException(
            status_code=403,
            detail="Invalid API key"
        )

    with engine.begin() as conn:

        result = conn.execute(text("""
            SELECT *
            FROM cansat
            ORDER BY fecha ASC
        """))

        data = [
            dict(row._mapping)
            for row in result
        ]

    return {
        "data": data
    }

# =========================
# RESET DATABASE
# =========================
@app.post("/reset")
def reset(
    x_api_key: str = Header(None)
):

    if x_api_key != API_KEY:

        raise HTTPException(
            status_code=403,
            detail="Invalid API key"
        )

    with engine.begin() as conn:

        conn.execute(text("""
            TRUNCATE TABLE cansat
        """))

    return {
        "status": "database reset"
    }
