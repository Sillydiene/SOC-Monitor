
def collect_logs(file_path):
    """
    Read a log file and return its lines.
    """

    events = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if line:
                    events.append(line)

    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")

    except PermissionError:
        print(f"Error: Permission denied: {file_path}")

    return events
