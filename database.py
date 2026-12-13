import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "taskflow.db"


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize_database():

    with connect() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks(
                task_id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                category TEXT,
                priority TEXT,
                deadline TEXT,
                estimated_hours REAL,
                status TEXT DEFAULT 'Pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS dependencies(
                dependency_id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER NOT NULL,
                dependent_task_id INTEGER NOT NULL,
                UNIQUE(task_id, dependent_task_id),
                FOREIGN KEY(task_id) REFERENCES tasks(task_id)
                    ON DELETE CASCADE,
                FOREIGN KEY(dependent_task_id) REFERENCES tasks(task_id)
                    ON DELETE CASCADE
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS schedule(
                schedule_id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER NOT NULL,
                schedule_date TEXT,
                start_time TEXT,
                end_time TEXT,
                FOREIGN KEY(task_id) REFERENCES tasks(task_id)
                    ON DELETE CASCADE
            )
        """)


def add_task(title, description, category,
             priority, deadline, hours):

    with connect() as conn:

        conn.execute("""
            INSERT INTO tasks
            (title, description, category, priority,
             deadline, estimated_hours)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            title, description, category,
            priority, deadline, hours
        ))


def get_all_tasks():

    with connect() as conn:

        return conn.execute("""
            SELECT * FROM tasks
            ORDER BY task_id DESC
        """).fetchall()


def update_task(task_id, title, description,
                category, priority, deadline, hours):

    with connect() as conn:

        conn.execute("""
            UPDATE tasks
            SET title=?, description=?, category=?,
                priority=?, deadline=?, estimated_hours=?
            WHERE task_id=?
        """, (
            title, description, category,
            priority, deadline, hours, task_id
        ))


def delete_task(task_id):

    with connect() as conn:

        conn.execute(
            "DELETE FROM tasks WHERE task_id=?",
            (task_id,)
        )


def update_task_status(task_id, status):

    with connect() as conn:

        conn.execute(
            "UPDATE tasks SET status=? WHERE task_id=?",
            (status, task_id)
        )


def get_statistics():

    with connect() as conn:

        total = conn.execute(
            "SELECT COUNT(*) FROM tasks"
        ).fetchone()[0]

        completed = conn.execute(
            "SELECT COUNT(*) FROM tasks WHERE status='Completed'"
        ).fetchone()[0]

        pending = conn.execute(
            "SELECT COUNT(*) FROM tasks WHERE status='Pending'"
        ).fetchone()[0]

        overdue = conn.execute("""
            SELECT COUNT(*) FROM tasks
            WHERE status != 'Completed'
            AND deadline < date('now')
        """).fetchone()[0]

    return total, completed, pending, overdue


def add_dependency(task_id, dependent_id):

    with connect() as conn:

        conn.execute("""
            INSERT INTO dependencies(task_id, dependent_task_id)
            VALUES (?, ?)
        """, (task_id, dependent_id))


def get_dependencies():

    with connect() as conn:

        return conn.execute(
            "SELECT * FROM dependencies"
        ).fetchall()


def save_schedule(task_id, schedule_date, start, end):

    with connect() as conn:

        conn.execute("""
            INSERT INTO schedule
            (task_id, schedule_date, start_time, end_time)
            VALUES (?, ?, ?, ?)
        """, (task_id, schedule_date, start, end))


def clear_schedule():

    with connect() as conn:
        conn.execute("DELETE FROM schedule")


def get_schedule():

    with connect() as conn:

        return conn.execute("""
            SELECT s.*, t.title, t.priority
            FROM schedule s
            JOIN tasks t ON s.task_id=t.task_id
            ORDER BY s.schedule_date, s.start_time
        """).fetchall()