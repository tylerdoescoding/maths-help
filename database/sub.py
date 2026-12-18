import streamlit as st
import sqlite3, bcrypt
import numpy as np
import pandas as pd
from datetime import date, datetime, timedelta
from database.connection import get_connection
from io import BytesIO

def FindApprovedSubscriptions(userid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT * FROM Subscriptions 
    WHERE user_id = ?
    AND Status = 'Approved'
    """, (userid,)
    )
    users = cursor.fetchone()
    conn.close()
    return users

def FetchExpirationDate(userid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT MAX(Date_Expire) AS Date_Expire
    FROM Subscriptions 
    WHERE user_id = ?
    AND Status = 'Approved'
    """, (userid,)
    )
    users = cursor.fetchone()
    conn.close()
    if users is not None:
        return users['Date_Expire']
    else:
        return date(1111,1,1)

def SubscriptionData(user_id, months, evidence):
    conn = get_connection()
    cursor = conn.cursor()
    evidence_bytes = evidence.read()
    cursor.execute(
    """
    INSERT INTO Subscriptions ('Date_Paid', 'user_id', 'months', 'Evidence', 'Status')
    VALUES (?, ?, ?, ?, 'Pending')"""
    ,(date.today(), user_id, months, evidence_bytes)
    )
    conn.commit()
    conn.close()

def AddSubscription(user_id, months):
    months_int = int(months)
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    "SELECT Credits FROM Users WHERE user_id = ?", (user_id,)
    )
    users = cursor.fetchone()
    cursor.execute(
    """
    UPDATE Users
    SET Credits = ?
    WHERE user_id = ?
    """
    ,(users['Credits'] + 20*months_int, user_id)
    )
    subscription_details = FindApprovedSubscriptions(user_id)
    if subscription_details is None: 
        base_date = date.today()
    else:
        raw_date = datetime.strptime(subscription_details['Date_Expire'], "%Y-%m-%d").date()
        base_date = max(raw_date, date.today())
    date_expire = base_date + timedelta(days=30*months_int)
    cursor.execute(
    "SELECT subscription_id FROM Subscriptions WHERE user_id = ? AND Status = 'Pending'", (user_id,)
    )
    sub_id = cursor.fetchone()
    cursor.execute(
    """
    UPDATE Subscriptions
    SET Date_Expire = ?, Status = 'Approved'
    WHERE user_id = ?
    AND subscription_id = ?
    AND Status = 'Pending'
    """,
    (date_expire, user_id, sub_id['subscription_id'])
    )
    conn.commit()
    conn.close()

def RejectSubscription(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    UPDATE Subscriptions
    SET Status = 'Rejected'
    WHERE user_id = ?
    AND Status = 'Pending'
    """, (user_id, )
    )
    conn.commit()
    conn.close()

def SubscriptionsDataframe():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT Date_Paid, user_id, months FROM Subscriptions WHERE Status = 'Pending'")
    subs = cursor.fetchall()
    conn.close()
    dataframe = {
        "Date paid": [],
        "User ID": [],
        "Months": []
        }
    df = pd.DataFrame(dataframe)
    for i in subs:
        row = dict(i)
        df.loc[len(df)] = [row['Date_Paid'],row['user_id'],row['months']]
    return df

def CheckPending(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    "SELECT 1 FROM Subscriptions WHERE user_id = ? AND Status = 'Pending'", (user_id,)
    )
    pending_subs = cursor.fetchone()
    if pending_subs is not None:
        st.error('You already have a pending subscription being processed!')
    conn.close()

def FetchEvidence(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    "SELECT * FROM Subscriptions WHERE user_id = ? AND Status = 'Pending'", (user_id,)
    )
    user = cursor.fetchone()
    conn.close()
    if user is None:
        return None
    else:
        pic = BytesIO(user['Evidence'])
        return pic

def ExpireSubscriptions(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE Subscriptions
    SET Status = 'Expired'
    WHERE user_id = ?
    AND Date_Expire <= ?
    AND Status = 'Approved'
    """
    ,(user_id, date.today().isoformat()))
    transitions = cursor.rowcount
    conn.commit()
    conn.close()
    return transitions
    





