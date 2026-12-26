from database.connection import get_connection
import streamlit as st
import bcrypt

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.executescript("""
        CREATE TABLE IF NOT EXISTS "Users" (
        "user_id"	INTEGER NOT NULL UNIQUE,
        "Username"	TEXT NOT NULL UNIQUE,
        "Password"	TEXT NOT NULL,
        "IsAdmin"	INTEGER NOT NULL,
        "Credits"	INTEGER NOT NULL DEFAULT 0,
        "DoA"	DATE NOT NULL,
        "Email"	TEXT NOT NULL UNIQUE,
        PRIMARY KEY("user_id" AUTOINCREMENT)
        );  

        CREATE TABLE IF NOT EXISTS "Topic" (
        "topic_id"	INTEGER NOT NULL UNIQUE,
        "paper"	TEXT,
        "name"	TEXT,
        "is_active"	TEXT,
        PRIMARY KEY("topic_id" AUTOINCREMENT)
        );

        CREATE TABLE IF NOT EXISTS "Questions" (
        "question_id"	INTEGER NOT NULL UNIQUE,
        "topic_id"	INTEGER,
        "user_id"	INTEGER NOT NULL,
        "Question_Photo"	BLOB NOT NULL,
        "Attempt_Photo"	BLOB NOT NULL,
        "Addressed"	TEXT NOT NULL DEFAULT 'Pending',
        "Cost"	INTEGER,
        "Deadline"	DATE NOT NULL,
        "title"	TEXT NOT NULL,
        "assigned_admin"	TEXT,
        "topic_note"	TEXT,
        PRIMARY KEY("question_id" AUTOINCREMENT),
        FOREIGN KEY("topic_id") REFERENCES "Topic"("topic_id"),
        FOREIGN KEY("user_id") REFERENCES "Users"("user_id")
        );
        
        CREATE TABLE IF NOT EXISTS "Answers" (
        "question_id"	INTEGER NOT NULL,
        "answer_id"	INTEGER NOT NULL,
        "solution"	BLOB NOT NULL,
        "feedback"	TEXT NOT NULL,
        "practice_question"	BLOB NOT NULL,
        PRIMARY KEY("answer_id" AUTOINCREMENT),
        FOREIGN KEY("question_id") REFERENCES "Questions"("question_id")
        );

        CREATE TABLE IF NOT EXISTS "Notifications" (
        "notif_id"	INTEGER NOT NULL,
        "user_id"	INTEGER NOT NULL,
        "type"	TEXT NOT NULL,
        "notif_text"	TEXT NOT NULL,
        "read"	INTEGER NOT NULL,
        "created_at"	TIMESTAMP DEFAULT (datetime('now', 'localtime')),
        PRIMARY KEY("notif_id" AUTOINCREMENT),
        FOREIGN KEY("user_id") REFERENCES "Users"("user_id")
        );

        CREATE TABLE IF NOT EXISTS "Replies" (
        "message_id"	INTEGER NOT NULL UNIQUE,
        "user_id"	INTEGER NOT NULL,
        "question_id"	INTEGER NOT NULL,
        "role"	TEXT NOT NULL,
        "message_text"	TEXT NOT NULL,
        "created_at"	TIMESTAMP DEFAULT (datetime('now', 'localtime')),
        "message_image"	BLOB,
        PRIMARY KEY("message_id" AUTOINCREMENT),
        FOREIGN KEY("question_id") REFERENCES "Questions"("question_id"),
        FOREIGN KEY("user_id") REFERENCES "Users"("user_id")
        );

        CREATE TABLE IF NOT EXISTS "Subscriptions" (
        "subscription_id"	INTEGER NOT NULL UNIQUE,
        "Date_Paid"	DATE NOT NULL,
        "user_id"	INTEGER NOT NULL,
        "Date_Expire"	DATE,
        "Evidence"	BLOB NOT NULL,
        "months"	INTEGER NOT NULL,
        "Status"	TEXT NOT NULL,
        PRIMARY KEY("subscription_id" AUTOINCREMENT),
        FOREIGN KEY("user_id") REFERENCES "Users"("user_id")
        ); 
        """)
        existing_admin = cursor.execute(
        "SELECT 1 FROM Users WHERE IsAdmin = 1 LIMIT 1"
        ).fetchone()
        if existing_admin:
            return

        admin_email = st.secrets.get("bootstrap_admin_email")
        admin_username = st.secrets.get("bootstrap_admin_username")
        admin_password = st.secrets.get("bootstrap_admin_password")
        if not (admin_email and admin_username and admin_password):
            return

        password_hash = bcrypt.hashpw(
            admin_password.encode("utf-8"), bcrypt.gensalt()
        )
        cursor.execute(
            """
            INSERT OR IGNORE INTO Users
                (Username, Password, IsAdmin, Credits, DoA, Email)
            VALUES (?, ?, 1, 0, date('now'), ?)
            """,
            (admin_username, password_hash, admin_email),
        )
        conn.commit()
    finally:
        conn.close()