import sqlite3

from config import path_db
from db import queries


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.thing_table)
    conn.commit()
    conn.close()


def add_thing(thing):
    cann = sqlite3.connect(path_db)
    cursor = cann.cursor()
    cursor.execute(queries.insert_thing, (thing,))
    cann.commit()
    thing_id = cursor.lastrowid
    cann.close()
    return thing_id


def get_things(filter_type="all"):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == "completed":
        cursor.execute(queries.select_things_completed)
    elif filter_type == "uncompleted":
        cursor.execute(queries.select_things_uncompleted)
    else:
        cursor.execute(queries.select_thing)

    things = cursor.fetchall()
    conn.close()
    return things


def update_thing(thing_id, new_thing):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.update_thing, (new_thing, thing_id))
    conn.commit()
    conn.close()


def toggle_thing(thing_id, is_completed):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.update_thing_status, (int(is_completed), thing_id))
    conn.commit()
    conn.close()


def delete_thing(thing_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.delete_thing, (thing_id,))
    conn.commit()
    conn.close()