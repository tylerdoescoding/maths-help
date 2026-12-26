import sqlite3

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

def PopulateTopics():
    conn = get_connection()
    cursor = conn.cursor()
    layer_1 = ["Y9 Mathematics", "GCSE Statistics", "0580 Mathematics", "0606 Additional Mathematics", "9709 Pure", "9709 Applied", "9231 Further Pure", "9231 Further Applied"]
    layer_2 = {"Y9 Mathematics": ["Number", "Algebra", "Geometry", "Probability and Statistics", "Other"],
           "GCSE Statistics": ["Data Representation", "Correlation", "Binomial Distribution", "Probability", "Other"],
           "0580 Mathematics": ["Number", "Algebra", "Geometry", "Trigonometry", "Probability and Statistics", "Other"],
           "0606 Additional Mathematics": ["Algebra", "Geometry", "Trigonometry", "Calculus", "Permutations and Combinations", "Other"],
           "9709 Pure": ["P1 Algebra", "P3 Algebra", "Geometry", "Trigonometry", "P1 Calculus", "P3 Calculus", "Complex Numbers", "Other"],
           "9709 Applied": ["Mechs: SUVAT", "Mechs: Systems and Equilibrium", "Mechs: Calculus", "Stats: Data Representation", "Stats: Probability", "Stats: Discrete Random Variables and Probability Distributions", "Stats: Permutations and Combinations", "Other"],
           "9231 Further Pure": ["FP1 Algebra", "FP2 Algebra", "FP1 Matrices", "FP2 Matrices", "Polar Coordinates and Coordinate Geometry", "Calculus", "Complex Numbers", "Other"],
           "9231 Further Applied": ["FMechs: Projectiles", "FMechs: Equilibrium", "FMechs: Hooke's Law", "FMechs: Circular Motion", "FMechs: Momentum", "FMechs: Calculus", "FStats: Continuous Random Variables", "FStats: t-tests", "FStats: chi-squared tests", "FStats: Non-parametric tests", "FStats: Probability generating functions", "Other"]
    }
    for syllabus in layer_1:
        for topic in layer_2[syllabus]:
            cursor.execute("SELECT * FROM Topic WHERE paper = ? AND name = ?",(syllabus,topic))
            if cursor.fetchone() is None:
                cursor.execute("""
                INSERT INTO Topic ("paper", "name", "is_active")
                VALUES (?, ?, ?)
                """
                ,(syllabus, topic, "Active")
                )
    conn.commit()
    conn.close()




