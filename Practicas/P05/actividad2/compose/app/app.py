"""Contador de visitas: Flask + PostgreSQL."""
import os

import psycopg
from flask import Flask

app = Flask(__name__)

SQL_TABLA = """CREATE TABLE IF NOT EXISTS contador (
    id INTEGER PRIMARY KEY,
    visitas BIGINT NOT NULL
)"""
SQL_SUMAR = """INSERT INTO contador (id, visitas) VALUES (1, 1)
ON CONFLICT (id) DO UPDATE SET visitas = contador.visitas + 1
RETURNING visitas"""


def conectar():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=3,
    )


@app.get("/")
def inicio():
    # El bloque with confirma la transacción y cierra la conexión
    with conectar() as conn:
        conn.execute(SQL_TABLA)
        visitas = conn.execute(SQL_SUMAR).fetchone()[0]
    return (
        "<h1>Contador de visitas · Equipo 2</h1>"
        f"<p>Visitas guardadas en PostgreSQL: <strong>{visitas}</strong></p>"
    )


@app.get("/favicon.ico")
def favicon():
    return "", 204
