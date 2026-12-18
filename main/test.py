#import sqlite3
#conn = sqlite3.connect("UsersDatabase.db")
#conn.row_factory = sqlite3.Row
#cursor = conn.cursor()

#conn.execute(
#"""
#INSERT INTO Users 
#VALUES (?, ?, ?, ?)
#""", ("1000", "tylerlikesmath", "ihwf(&@(d9un", 0)
#)
#conn.commit()
#conn.close()

#cursor.execute(
#"SELECT * FROM Users WHERE user_id = ?", ("1000",)
#)
#user = cursor.fetchone()
#print(user['username'])

#cursor.execute(
#"""
#UPDATE Users
#SET Username = ?
#WHERE user_id = ?
#""", ("tylerlovesmath","1000",)
#)
#conn.commit()

#cursor.execute(
#"DELETE FROM Users WHERE user_id = ?", ("1000",)
#)
#conn.commit()
#conn.close()
import sqlite3
import pandas as pd

def get_connection():
    conn = sqlite3.connect("UsersDatabase.db")
    conn.row_factory = sqlite3.Row
    return conn

def FindId(userid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    "SELECT 1 FROM Users WHERE user_id = ?", (userid,)
    )
    users = cursor.fetchone()
    conn.close()
    if users is not None:
        return True
    else:
        return False

def UpdateDataframe():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT question_id, user_id, Deadline FROM Questions WHERE Addressed = 'Pending'")
    data = cursor.fetchall()
    conn.close()
    dataframe = {
        "Question ID": [],
        "User ID": [],
        "Deadline": []
        }
    df = pd.DataFrame(dataframe)
    for i in data:
        row = dict(i)
        df.loc[len(df)] = [row['question_id'],row['user_id'],row['Deadline']]
    return df

def Addressed(questionid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    UPDATE Questions
    SET Addressed = 'Addressed'
    WHERE question_id = ?
    """,
    (questionid,)
    )
    conn.commit()
    conn.close()

def GetState(questionid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT Addressed FROM Questions
    WHERE question_id = ?
    """,
    (questionid,)
    )
    state = cursor.fetchone()
    conn.commit()
    conn.close()
    return state['Addressed']

def get_connection():
    conn = sqlite3.connect("UsersDatabase.db")
    conn.row_factory = sqlite3.Row
    return conn

# conn = get_connection()
# cursor = conn.cursor()
# cursor.execute(
# """
# DELETE FROM Notifications
# WHERE read = 0
# """
# )
# conn.commit()
# conn.close()








