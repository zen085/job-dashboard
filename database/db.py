import sqlite3
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(os.path.dirname(BASE_DIR),"database","jobs.db")



def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        company TEXT,
        url TEXT UNIQUE,
        category TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_jobs(jobs):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for job in jobs:
        cursor.execute("""
        INSERT OR IGNORE INTO jobs(title, company, url, category)
        VALUES (?, ?, ?, ?)
        """, (
            job.get("title"),
            job.get("company_name"),
            job.get("url"),
            job.get("category")
        ))

    conn.commit()
    conn.close()