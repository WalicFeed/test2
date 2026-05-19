tasks_table = """
CREATE TABLE IF NOT EXISTS things_to_buy (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    thing TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
"""

insert_task = """
INSERT INTO things_to_buy (thing)
VALUES (?)
"""

select_task = """
SELECT id, thing, completed
FROM things_to_buy
"""

select_tasks_completed = """
SELECT id, thing, completed
FROM things_to_buy
WHERE completed = 1
"""

select_task_uncompleted = """
SELECT id, thing, completed
FROM things_to_buy
WHERE completed = 0
"""

update_task = """
UPDATE things_to_buy
SET thing = ?
WHERE id = ?
"""

update_task_status = """
UPDATE things_to_buy
SET completed = ?
WHERE id = ?
"""

delete_task = """
DELETE FROM things_to_buy
WHERE id = ?
"""

delete_completed_tasks = """
DELETE FROM things_to_buy
WHERE completed = 1
"""