
import sqlite3

DATABASE_PATH = "database/soc.db"


def create_database():
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    # Create events table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            ip_address TEXT NOT NULL,
            username TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    cursor.execute("""
    DELETE FROM events
    WHERE id NOT IN (
        SELECT MIN(id)
        FROM events
        GROUP BY timestamp, ip_address, username, status
    )
 """)

    # Prevent duplicate events
    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS idx_events_unique
        ON events (timestamp, ip_address, username, status)
    """)

    connection.commit()
    connection.close()

    print("Database and events table created successfully.")


def insert_events(events):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    inserted_count = 0

    for event in events:
        cursor.execute("""
            INSERT OR IGNORE INTO events (
                timestamp,
                ip_address,
                username,
                status
            )
            VALUES (?, ?, ?, ?)
        """, (
            event["timestamp"],
            event["ip_address"],
            event["username"],
            event["status"]
        ))

        inserted_count += cursor.rowcount

    connection.commit()
    connection.close()

    print(f"{inserted_count} new events inserted successfully.")
