
import sqlite3

DATABASE_PATH = "database/soc.db"


def get_event_statistics(database_path=DATABASE_PATH):

    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()

    # Count total events
    cursor.execute("SELECT COUNT(*) FROM events")
    total_events = cursor.fetchone()[0]

    # Count successful logins
    cursor.execute("""
        SELECT COUNT(*) FROM events
        WHERE status = 'SUCCESS'
    """)
    successful_logins = cursor.fetchone()[0]

    # Count failed logins
    cursor.execute("""
        SELECT COUNT(*) FROM events
        WHERE status = 'FAILED'
    """)
    failed_logins = cursor.fetchone()[0]

    # Count unique IP addresses
    cursor.execute("""
        SELECT COUNT(DISTINCT ip_address) FROM events
    """)
    unique_ips = cursor.fetchone()[0]

    connection.close()

    return {
        "total_events": total_events,
        "successful_logins": successful_logins,
        "failed_logins": failed_logins,
        "unique_ips": unique_ips
    }
