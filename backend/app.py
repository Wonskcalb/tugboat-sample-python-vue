import os

import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

SCHEMA = """
    CREATE TABLE IF NOT EXISTS notes (
        id serial PRIMARY KEY,
        text text NOT NULL,
        created_at timestamptz DEFAULT now()
    )
"""

schema_ready = False


def db(sql, params=(), fetch=False):
    global schema_ready
    conn = psycopg2.connect(os.environ["DATABASE_URL"], connect_timeout=3)
    try:
        with conn, conn.cursor() as cur:
            if not schema_ready:
                cur.execute(SCHEMA)
                schema_ready = True
            cur.execute(sql, params)
            return cur.fetchall() if fetch else None
    finally:
        conn.close()


try:
    db("SELECT 1")
except Exception:
    # The server must start even when the database is down; the schema is created on first use.
    pass


@app.errorhandler(psycopg2.Error)
def database_unavailable(_error):
    return jsonify(error="database unavailable"), 503


@app.get("/api/health")
def health():
    try:
        db("SELECT 1")
        database = "ok"
    except Exception:
        database = "down"
    return jsonify(status="ok", db=database)


@app.get("/api/notes")
def list_notes():
    rows = db("SELECT id, text, created_at FROM notes ORDER BY id DESC", fetch=True)
    return jsonify([{"id": i, "text": t, "created_at": c.isoformat()} for i, t, c in rows])


@app.post("/api/notes")
def add_note():
    body = request.get_json(silent=True)
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return jsonify(error="text is required"), 400
    i, t, c = db(
        "INSERT INTO notes (text) VALUES (%s) RETURNING id, text, created_at",
        (text.strip(),),
        fetch=True,
    )[0]
    return jsonify(id=i, text=t, created_at=c.isoformat()), 201
