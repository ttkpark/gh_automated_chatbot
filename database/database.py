# database/database.py

import sqlite3

def initialize_database():
    """Initializes the database and creates the tables if they don't exist."""
    conn = sqlite3.connect('bot.db')
    c = conn.cursor()

    # Create users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            telegram_id INTEGER UNIQUE
        )
    ''')

    # Create tasks table
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            task_type TEXT,
            schedule TEXT,
            channel_id INTEGER,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    conn.commit()
    conn.close()

def add_user(telegram_id):
    """Adds a new user to the database."""
    conn = sqlite3.connect('bot.db')
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO users (telegram_id) VALUES (?)", (telegram_id,))
    conn.commit()
    conn.close()

def get_user(telegram_id):
    """Gets a user by their Telegram ID."""
    conn = sqlite3.connect('bot.db')
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE telegram_id = ?", (telegram_id,))
    user = c.fetchone()
    conn.close()
    return user

def add_task(user_id, task_type, schedule, channel_id):
    """Adds a new task for a user."""
    conn = sqlite3.connect('bot.db')
    c = conn.cursor()
    c.execute("INSERT INTO tasks (user_id, task_type, schedule, channel_id) VALUES (?, ?, ?, ?)",
              (user_id, task_type, schedule, channel_id))
    conn.commit()
    conn.close()

def get_tasks(user_id):
    """Gets all tasks for a user."""
    conn = sqlite3.connect('bot.db')
    c = conn.cursor()
    c.execute("SELECT * FROM tasks WHERE user_id = ?", (user_id,))
    tasks = c.fetchall()
    conn.close()
    return tasks

def get_tasks_with_users():
    """Gets all tasks with their associated user's telegram_id."""
    conn = sqlite3.connect('bot.db')
    c = conn.cursor()
    c.execute('''
        SELECT users.telegram_id, tasks.task_type, tasks.schedule, tasks.channel_id
        FROM tasks
        JOIN users ON tasks.user_id = users.id
    ''')
    tasks = c.fetchall()
    conn.close()
    return tasks
