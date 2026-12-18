import streamlit as st
from database.connection import get_connection

def MarkRead(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    UPDATE Notifications
    SET read = 1
    WHERE read = 0
    AND user_id = ?
    """, (user_id, )
    )
    conn.commit()
    conn.close()

def FetchUnreadNotifs(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT * FROM Notifications
    WHERE user_id = ?
    AND read = 0
    """, (user_id, )
    )
    notifs = cursor.fetchall()
    conn.close()
    return notifs

def FetchSubscriptionNotifs(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT * FROM Notifications
    WHERE user_id = ?
    AND read = 0
    AND Type = 'Subscription'
    """, (user_id, )
    )
    notifs = cursor.fetchall()
    conn.close()
    return notifs

def FetchQuestionNotifs(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT * FROM Notifications
    WHERE user_id = ?
    AND read = 0
    AND Type = 'Question'
    """, (user_id, )
    )
    notifs = cursor.fetchall()
    conn.close()
    return notifs

def SubscriptionUserNotif(user_id, text):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    INSERT INTO Notifications ('user_id', 'type', 'notif_text', 'read')
    VALUES (?,'Subscription',?,0)
    """, (user_id, text)
    )
    conn.commit()
    conn.close()

def SubscriptionAdminNotif(text):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT user_id FROM Users
    WHERE IsAdmin = 1
    """
    )
    admins = cursor.fetchall()
    for i in admins:
        cursor.execute(
        """
        INSERT INTO Notifications ('user_id', 'type', 'notif_text', 'read')
        VALUES (?,'Subscription',?,0)
        """, (i['user_id'], text)
        )
    conn.commit()
    conn.close()

def QuestionUserNotif(user_id, text):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    INSERT INTO Notifications ('user_id', 'type', 'notif_text', 'read')
    VALUES (?,'Question',?,0)
    """, (user_id, text)
    )
    conn.commit()
    conn.close()

def QuestionAdminNotif(text):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT user_id FROM Users
    WHERE IsAdmin = 1
    """
    )
    admins = cursor.fetchall()
    for i in admins:
        cursor.execute(
        """
        INSERT INTO Notifications ('user_id', 'type', 'notif_text', 'read')
        VALUES (?,'Question',?,0)
        """, (i['user_id'], text)
        )
    conn.commit()
    conn.close()

