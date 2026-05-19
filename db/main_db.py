import sqlite3

from config import path_db
from db import queries


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.tasks_table)
    conn.commit()
    conn.close()


def add_thing(thing):
    cann = sqlite3.connect(path_db)
    cursor = cann.cursor()
    cursor.execute(queries.insert_task, (thing,))
    cann.commit()
    task_id = cursor.lastrowid
    cann.close()
    return task_id


def get_tasks(filter_type="all"):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == "completed":
        cursor.execute(queries.select_tasks_completed)
    elif filter_type == "uncompleted":
        cursor.execute(queries.select_task_uncompleted)
    else:
        cursor.execute(queries.select_task)

    tasks = cursor.fetchall()
    conn.close()
    return tasks


def update_task(task_id, new_task):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.update_task, (new_task, task_id))
    conn.commit()
    conn.close()


def toggle_task(task_id, is_completed):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.update_task_status, (int(is_completed), task_id))
    conn.commit()
    conn.close()


def delete_task(task_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.delete_task, (task_id,))
    conn.commit()
    conn.close()