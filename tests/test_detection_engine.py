
from src.detection_engine import (
    detect_failed_logins,
    detect_success_after_failures
)


def test_detect_failed_logins():

    events = [
        {
            "timestamp": "2026-12-23 09:00:00",
            "ip_address": "192.168.1.50",
            "username": "admin",
            "status": "FAILED"
        },
        {
            "timestamp": "2026-12-23 09:01:00",
            "ip_address": "192.168.1.50",
            "username": "admin",
            "status": "FAILED"
        },
        {
            "timestamp": "2026-12-23 09:02:00",
            "ip_address": "192.168.1.50",
            "username": "admin",
            "status": "FAILED"
        }
    ]

    alerts = detect_failed_logins(events)

    assert len(alerts) == 1
    assert alerts[0]["ip_address"] == "192.168.1.50"
    assert alerts[0]["severity"] == "HIGH"


def test_detect_success_after_failures():

    events = [
        {
            "timestamp": "2026-12-23 10:00:00",
            "ip_address": "192.168.1.60",
            "username": "user1",
            "status": "FAILED"
        },
        {
            "timestamp": "2026-12-23 10:01:00",
            "ip_address": "192.168.1.60",
            "username": "user1",
            "status": "FAILED"
        },
        {
            "timestamp": "2026-12-23 10:02:00",
            "ip_address": "192.168.1.60",
            "username": "user1",
            "status": "SUCCESS"
        }
    ]

    alerts = detect_success_after_failures(events)

    assert len(alerts) == 1
    assert alerts[0]["ip_address"] == "192.168.1.60"
    assert alerts[0]["severity"] == "MEDIUM"
