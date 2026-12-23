
import json
import csv
import os


def export_json(events, alerts):

    os.makedirs("reports", exist_ok=True)

    report = {
        "total_events": len(events),
        "total_alerts": len(alerts),
        "events": events,
        "alerts": alerts
    }

    with open(
        "reports/soc_report.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(report, file, indent=4)

    print("JSON report exported successfully.")


def export_csv(events):

    os.makedirs("reports", exist_ok=True)

    if not events:
        print("No events available for CSV export.")
        return

    with open(
        "reports/soc_events.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = [
            "timestamp",
            "ip_address",
            "username",
            "status"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(events)

    print("CSV report exported successfully.")
