
import sqlite3

from src.soc_statistics import get_event_statistics


def test_event_statistics(tmp_path):

    # Create a temporary database
    database_path = tmp_path / "test_soc.db"

    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()

    # Create events table
    cursor.execute("""
        CREATE TABLE events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            ip_address TEXT,
            username TEXT,
            status TEXT
        )
    """)

    # Insert test events
    events = [
        ("2026-12-23 09:00:00", "192.168.1.10", "admin", "FAILED"),
        ("2026-12-23 09:01:00", "192.168.1.10", "admin", "FAILED"),
        ("2026-12-23 09:02:00", "192.168.1.10", "admin", "SUCCESS"),
        ("2026-12-23 09:03:00", "192.168.1.20", "user1", "SUCCESS"),
    ]

    cursor.executemany("""
        INSERT INTO events (timestamp, ip_address, username, status)
        VALUES (?, ?, ?, ?)
    """, events)

    connection.commit()
    connection.close()

    # Execute statistics
    stats = get_event_statistics(str(database_path))

    # Verify results
    assert stats["total_events"] == 4
    assert stats["successful_logins"] == 2
    assert stats["failed_logins"] == 2
    assert stats["unique_ips"] == 2
