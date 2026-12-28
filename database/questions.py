import streamlit as st
import sqlite3, bcrypt, importlib
import numpy as np
import pandas as pd
from io import BytesIO
from datetime import date, timedelta
from database.connection import get_connection

def InsertQuestion(topicid, userid, deadline, question, attempt, title, sidenote):
    conn = get_connection()
    cursor = conn.cursor()
    question_bytes = question.read()
    if attempt is not None:
        attempt_bytes = attempt.read()
    else:
        attempt_bytes = None
    cursor.execute(
    """
    INSERT INTO Questions('topic_id','user_id','Question_Photo','Attempt_Photo','Deadline','title', 'topic_note')
    VALUES (?,?,?,?,?,?,?)
    """
    ,(topicid, userid, question_bytes, attempt_bytes, deadline, title, sidenote)
    )   
    conn.commit()
    conn.close()

def InsertTopic(name, grade):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    INSERT INTO Topic('Name','Grade')
    VALUES (?,?)
    """
    ,(name, grade)
    )   
    conn.commit()
    conn.close()

def FindQ(questionid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    "SELECT * FROM Questions WHERE question_id = ?", (questionid,)
    )
    question = cursor.fetchone()
    conn.close()
    return question

def FindQFromTitle(title):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    "SELECT * FROM Questions WHERE title = ?", (title,)
    )
    question = cursor.fetchone()
    conn.close()
    return question

def FindAns(questionid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    "SELECT * FROM Answers WHERE question_id = ?", (questionid,)
    )
    answer = cursor.fetchone()
    conn.close()
    return answer

def UpdateDataframe():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT Questions.question_id, Questions.title, Users.Username, Questions.Deadline, Questions.Addressed, Topic.paper, Topic.name, Questions.topic_note FROM Questions, Topic, Users
    WHERE Questions.Addressed IN ('Pending', 'In Progress', 'Addressed')
    AND Questions.topic_id = Topic.topic_id
    AND Questions.user_id = Users.user_id
    ORDER BY Questions.Deadline ASC
    """)
    data = cursor.fetchall()
    conn.close()
    dataframe = {
        "Question ID": [],
        "Question Title": [],
        "Username": [],
        "Deadline": [],
        "Status": [],
        "Paper": [],
        "Topic Name": [],
        "Topic Notes": []
        }
    df = pd.DataFrame(dataframe)
    for i in data:
        row = dict(i)
        df.loc[len(df)] = [row['question_id'],row['title'],row['Username'],row['Deadline'], row['Addressed'], row['paper'], row['name'], row['topic_note']]
    return df

def UpdateArchivedDataframe():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT Questions.question_id, Questions.title, Users.Username, Questions.Deadline, Questions.Addressed, Topic.paper, Topic.name, Questions.topic_note FROM Questions, Topic, Users
    WHERE Questions.Addressed = 'Resolved'
    AND Questions.topic_id = Topic.topic_id
    AND Questions.user_id = Users.user_id
    ORDER BY Questions.Deadline ASC
    """)
    data = cursor.fetchall()
    conn.close()
    dataframe = {
        "Question ID": [],
        "Question Title": [],
        "Username": [],
        "Deadline": [],
        "Paper": [],
        "Topic Name": [],
        "Topic Notes": []
        }
    df = pd.DataFrame(dataframe)
    for i in data:
        row = dict(i)
        df.loc[len(df)] = [row['question_id'],row['title'],row['Username'],row['Deadline'], row['paper'], row['name'], row['topic_note']]
    return df

def StudentDataframe(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT Questions.title, Questions.Deadline, Questions.Addressed, Topic.paper, Topic.name, Questions.topic_note FROM Questions, Topic
    WHERE Questions.user_id = ?
    AND Questions.topic_id = Topic.topic_id
    """, (user_id, ))
    data = cursor.fetchall()
    conn.close()
    dataframe = {
        "Question Title": [],
        "Deadline": [],
        "Status": [],
        "Paper": [],
        "Topic Name": [],
        "Topic Notes": []
        }
    df = pd.DataFrame(dataframe)
    for i in data:
        row = dict(i)
        df.loc[len(df)] = [row['title'], row['Deadline'], row['Addressed'], row['paper'], row['name'], row['topic_note']]
    return df

def Response(questionid, solution, notes, practice):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    INSERT INTO Answers('question_id','solution','feedback','practice_question')
    VALUES (?, ?, ?, ?)
    """
    ,(questionid, solution, notes, practice)
    )
    conn.commit()
    conn.close()

def Resolved(questionid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    UPDATE Questions
    SET Addressed = 'Resolved'
    WHERE question_id = ?
    """,
    (questionid,)
    )

    conn.commit()
    conn.close()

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

def Processed(questionid, adminid, cost):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    UPDATE Questions
    SET Addressed = 'In Progress',
    assigned_admin = ?,
    Cost = ?
    WHERE question_id = ?
    AND Addressed = 'Pending'
    """,
    (adminid,cost,questionid)
    )
    conn.commit()
    conn.close()

def Denied(questionid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    UPDATE Questions
    SET Addressed = 'Denied'
    WHERE question_id = ?
    """,
    (questionid,)
    )
    conn.commit()
    conn.close()

def FindFinishedQuestions(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT Answers.solution, Answers.feedback, Answers.practice_question, Questions.question_id FROM Answers, Questions, Users
    WHERE Questions.user_id = Users.user_id
    AND Questions.question_id = Answers.question_id
    AND Users.user_id = ?
    AND Questions.Addressed = 'Addressed'
    """,(user_id,))
    questions = cursor.fetchall()
    conn.close()
    return questions
   
def FindDeniedQuestions(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT * FROM Questions, Users 
    WHERE Questions.user_id = Users.user_id
    AND Users.user_id = ?
    AND Questions.Addressed = 'Denied'
    """, (user_id,))
    denied = cursor.fetchone()
    conn.close()
    return denied

def FindReplies(question_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT message_text, role, user_id, created_at 
    FROM Replies
    WHERE question_id = ?
    ORDER BY created_at ASC
    """, (question_id,))
    replies = cursor.fetchall()
    conn.close()
    return replies

def ReplyMessage(user_id, question_id, role, text):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    INSERT INTO Replies ('user_id', 'question_id', 'role', 'message_text')
    VALUES (?,?,?,?)
    """, (user_id, question_id, role, text.strip()))
    conn.commit()
    conn.close()

def CheckAssignment(admin_id, question_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT * FROM Questions
    WHERE question_id = ?
    AND assigned_admin = ?
    """,
    (question_id, admin_id)
    )
    data = cursor.fetchone()
    conn.close()
    return data is not None

def GetTopicId(paper, name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT * FROM Topic
    WHERE paper = ?
    AND name = ?
    """,
    (paper, name)
    )
    data = cursor.fetchone()
    conn.close()
    return data["topic_id"]

def FetchFromTopicId(topicid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
    """
    SELECT * FROM Topic
    WHERE topic_id = ?
    """,
    (topicid)
    )
    data = cursor.fetchone()
    conn.close()
    return data



        



