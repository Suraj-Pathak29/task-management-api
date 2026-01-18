import sqlite3

def get_db_connection():
    con = sqlite3.connect("tasks.db")
    con.row_factory = sqlite3.Row
    return con

def create_tasks_table():
    con = get_db_connection()
    cursor = con.cursor()
    cursor.execute(""" CREATE TABLE IF NOT EXISTS tasks
                   (
                   id INTEGER PRIMARY KEY,
                   title TEXT NOT NULL,
                   completed INTEGER DEFAULT 0
                   )
                   """)
    con.commit()
    con.close()

def add_task_db(title):
    con = get_db_connection()
    cursor = con.cursor()
    cursor.execute("INSERT INTO tasks ('title' , 'completed' ) VALUES (? , ?)" , (title , 0))
    con.commit()
    con.close()


def get_all_tasks_db():
    con = get_db_connection()
    cursor = con.cursor()
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    con.close()
    tasks = []
    for row in rows:
        tasks.append({"id":row["id"],"title":row["title"],"completed":row["completed"]})
    return tasks
