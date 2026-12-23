from collections import defaultdict


def detect_failed_logins(events, threshold=3):

    failed_attempts = defaultdict(int)

    for event in events:

        if event["status"] == "FAILED":
            ip_address = event["ip_address"]

            failed_attempts[ip_address] += 1

    alerts = []

    for ip_address, attempts in failed_attempts.items():

        if attempts >= threshold:

            alert = {
                "ip_address": ip_address,
                "failed_attempts": attempts,
                "severity": "HIGH",
                "message": "Multiple failed login attempts detected"
            }

            alerts.append(alert)

    return alerts

def detect_success_after_failures(events, threshold=2):

    ip_attempts = defaultdict(int)
    alerts = []

    for event in events:

        ip_address = event["ip_address"]
        status = event["status"]

        if status == "FAILED":
            ip_attempts[ip_address] += 1

        elif status == "SUCCESS":

            if ip_attempts[ip_address] >= threshold:

                alerts.append({
                    "ip_address": ip_address,
                    "failed_attempts": ip_attempts[ip_address],
                    "severity": "MEDIUM",
                    "message": "Successful login after multiple failed attempts"
                })

            ip_attempts[ip_address] = 0

    return alerts