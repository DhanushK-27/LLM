import sqlite3

DATABASE = "database/llmops.db"


def initialize_database():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS prompts(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        prompt TEXT,

        intent TEXT,

        complexity TEXT,

        safety TEXT,

        timestamp TEXT,

        status TEXT

    )

    """)

    conn.commit()

    conn.close()


def save_prompt(prompt,
                intent,
                complexity,
                safety,
                timestamp,
                status):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO prompts(
        prompt,
        intent,
        complexity,
        safety,
        timestamp,
        status
    )

    VALUES(?,?,?,?,?,?)

    """, (

        prompt,

        intent,

        complexity,

        safety,

        timestamp,

        status

    ))

    conn.commit()

    conn.close()