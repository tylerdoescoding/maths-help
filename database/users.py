import streamlit as st
import sqlite3, bcrypt, importlib
import numpy as np
import importlib
from datetime import date, timedelta
from database.connection import get_connection
from database.sub import FindApprovedSubscriptions
import database.notif as notifs

importlib.reload(notifs)

def FindId(userid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    "SELECT * FROM Users WHERE user_id = ?", (userid,)
    )
    users = cursor.fetchone()
    conn.close()
    return users

def AddUser(username, password, email):
    isPlaced = True
    conn = get_connection()
    cursor = conn.cursor()
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password_bytes, salt)
    try:
        cursor.execute(
        """
        INSERT INTO Users ('Username', 'Password', 'IsAdmin', 'DoA', 'Email')
        VALUES (?, ?, ?, ?, ?)
        """, (username, hashed_password, 0, date.today(), email)
        )
        conn.commit()
    except sqlite3.Error:
        conn.rollback()
        isPlaced = False
    conn.close()
    return isPlaced

def FindUser(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    password_bytes = password.encode('utf-8')
    cursor.execute(
    "SELECT * FROM Users WHERE Username = ?", (username,)
    )
    user = cursor.fetchone()
    conn.close()
    if user is not None:
        if bcrypt.checkpw(password_bytes, user['Password']):
            return user
        else:
            return None
    else:
        return None

def UpdateUsername(userid, new_username):
    Changed = True
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
        """
        UPDATE Users
        SET Username = ?
        WHERE user_id = ?""",
        (new_username, userid,)
        )
        conn.commit()
    except sqlite3.Error:
        conn.rollback()
        Changed = False
    conn.close()
    return Changed

def DeductCredits(questionid, cost):
    Change = True
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT Users.Credits, Users.user_id FROM Users, Questions
    WHERE Users.user_id = Questions.user_id
    AND Questions.user_id = ?
    """, (questionid,)
    )
    credits = cursor.fetchone()
    new_credits = credits['Credits'] - cost
    if new_credits >= 0:
        cursor.execute(
        """
        UPDATE Users
        SET Credits = ?
        WHERE user_id = ?
        """, (new_credits, credits['user_id']))
    else:
        Change = False
    conn.commit()
    conn.close()
    return Change

def DeactivateSubscription(userid, text):
    conn = get_connection()
    cursor = conn.cursor()
    if FindApprovedSubscriptions(userid) is None:
        cursor.execute(
        """
        UPDATE Users
        SET Credits = 0
        WHERE user_id = ?
        """, (userid,))
        conn.commit()
        notifs.SubscriptionUserNotif(userid, text)
    conn.commit()
    conn.close()
    

