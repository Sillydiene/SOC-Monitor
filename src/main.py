from database import create_database, insert_events
from alert_manager import display_alerts
from report_generator import export_json, export_csv
from detection_engine import (
    detect_failed_logins,
    detect_success_after_failures
)
from visualization import generate_login_chart
from soc_statistics import get_event_statistics
from collector import collect_logs
from parser import parse_log_line

create_database()

log_files = [
    "data/auth.log",
    "data/windows_events.log"
]

all_events = []

for file_path in log_files:
    events = collect_logs(file_path)

    for event in events:
        parsed_event = parse_log_line(event)

        if parsed_event:
            all_events.append(parsed_event)

print("SOC MONITOR - MULTI LOG COLLECTOR")
print("---------------------------------")

for event in all_events:
    print(event)

insert_events(all_events)


print("---------------------------------")
print(f"Total events collected: {len(all_events)}")

# Run detection rules
failed_login_alerts = detect_failed_logins(all_events)

success_alerts = detect_success_after_failures(all_events)

# Combine all alerts
all_alerts = failed_login_alerts + success_alerts

# Display centralized alerts
display_alerts(all_alerts)

# Display event statistics
stats = get_event_statistics()
generate_login_chart(stats)

print("\nSOC MONITOR - STATISTICS")
print("========================")

print(f"Total events: {stats['total_events']}")
print(f"Successful logins: {stats['successful_logins']}")
print(f"Failed logins: {stats['failed_logins']}")
print(f"Unique IP addresses: {stats['unique_ips']}")

print("========================")
# Export security reports
export_json(all_events, all_alerts)

export_csv(all_events)