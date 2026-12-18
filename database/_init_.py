import sqlite3,bcrypt
from datetime import date

def get_connection():
    conn = sqlite3.connect("UsersDatabase.db")
    conn.row_factory = sqlite3.Row
    return conn

def FlushAllData():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Subscriptions")
    cursor.execute("DELETE FROM Users WHERE IsAdmin = 0")
    cursor.execute("DELETE FROM Questions")
    cursor.execute("DELETE FROM Topic")
    cursor.execute("DELETE FROM Answers")
    cursor.execute("DELETE FROM Replies")
    cursor.execute("DELETE FROM Notifications")
    cursor.execute("DELETE FROM sqlite_sequence")

    conn.commit()
    conn.close()

def AddColumn(table, column, type):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"PRAGMA table_info({table})")
    rows = cursor.fetchall()
    columns = [i[1] for i in rows]
    if column not in columns:
        cursor.execute(f"ALTER TABLE {table} ADD COLUMN {column} {type}")
    conn.commit()
    conn.close()

def DropColumn(table, column):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"PRAGMA table_info({table})")
    rows = cursor.fetchall()
    columns = [i[1] for i in rows]
    if column in columns:
        cursor.execute(f"ALTER TABLE {table} DROP COLUMN {column}")
    conn.commit()
    conn.close()

DropColumn("Questions", "assigned_admin")
AddColumn("Questions", "assigned_admin", "TEXT")

