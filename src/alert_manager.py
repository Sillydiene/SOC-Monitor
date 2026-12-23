def display_alerts(alerts):

    print("\nSOC MONITOR - ALERT MANAGER")
    print("============================")

    if not alerts:
        print("No security alerts detected.")
        return

    for index, alert in enumerate(alerts, start=1):

        print(f"\nAlert #{index}")
        print(f"IP Address: {alert['ip_address']}")
        print(f"Severity: {alert['severity']}")
        print(f"Failed Attempts: {alert['failed_attempts']}")
        print(f"Description: {alert['message']}")

    print("\n============================")
    print(f"Total security alerts: {len(alerts)}")