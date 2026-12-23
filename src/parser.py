def parse_log_line(line):
    """
    Convert a raw log line into structured data.
    """

    parts = line.split("|")

    if len(parts) != 4:
        return None

    timestamp = parts[0].strip()
    ip_address = parts[1].strip()
    username = parts[2].strip()
    status = parts[3].strip()

    return {
        "timestamp": timestamp,
        "ip_address": ip_address,
        "username": username,
        "status": status
    }