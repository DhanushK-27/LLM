import sqlite3


DATABASE = "database/llmops.db"


def create_tables():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS executions(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        session_id TEXT,

        timestamp TEXT,

        model TEXT,

        user_input TEXT,

        prompt TEXT,

        response TEXT,

        intent TEXT,

        latency REAL,

        prompt_tokens INTEGER,

        response_tokens INTEGER,

        total_tokens INTEGER,

        relevance REAL,

        correctness REAL,

        completeness REAL,

        clarity REAL,

        hallucination REAL,

        safety REAL,

        overall REAL,

        retry_count INTEGER,

        status TEXT

    )

    """)

    conn.commit()
    conn.close()