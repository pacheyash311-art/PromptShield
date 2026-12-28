import json, sqlite3
from contextlib import closing
from config import DB_PATH, SCHEMA_PATH

def run(sql, args=()):
    with closing(sqlite3.connect(DB_PATH)) as con, con:
        con.row_factory = sqlite3.Row
        return [dict(r) for r in con.execute(sql, args).fetchall()]

def init():
    run(SCHEMA_PATH.read_text())

def save(text, r):
    run("INSERT INTO scans (text, score, verdict, reasons) VALUES (?,?,?,?)",
        (text, r["score"], r["verdict"], json.dumps(r["reasons"])))

def recent(limit=50):
    return run("SELECT * FROM scans ORDER BY id DESC LIMIT ?", (limit,))

def stats():
    return run("SELECT verdict, COUNT(*) AS total FROM scans GROUP BY verdict")

def clear():
    run("DELETE FROM scans")
