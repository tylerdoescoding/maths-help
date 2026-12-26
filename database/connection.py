import sqlite3
from pathlib import Path
def get_connection():
    REPO_ROOT = Path(__file__).resolve().parent.parent
    DBPath = REPO_ROOT / "UsersDatabase.db"
    conn = sqlite3.connect("DBPath")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn