thing_table = """
CREATE TABLE IF NOT EXISTS things_to_buy (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    thing TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
"""

insert_thing = """
    INSERT INTO things_to_buy (thing) VALUES (?)
"""

select_thing = """
    SELECT id, thing, completed FROM things_to_buy
"""

select_things_completed = """
    SELECT id, thing, completed FROM things_to_buy WHERE completed = 1
"""

select_things_uncompleted = """
    SELECT id, thing, completed FROM things_to_buy WHERE completed = 0
"""

update_thing = """
    UPDATE things_to_buy SET thing = ? WHERE id = ?
"""

update_thing_status = """
    UPDATE things_to_buy SET completed = ? WHERE id = ?
"""

delete_thing = """
    DELETE FROM things_to_buy WHERE id = ?
"""

delete_completed_things = """
    DELETE FROM things_to_buy WHERE completed = 1
"""