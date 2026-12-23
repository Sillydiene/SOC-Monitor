from src.parser import parse_log_line


def test_parse_valid_log():

    line = "2026-12-21 09:15:20 | 192.168.1.10 | admin | FAILED"

    result = parse_log_line(line)

    assert result["timestamp"] == "2026-12-21 09:15:20"
    assert result["ip_address"] == "192.168.1.10"
    assert result["username"] == "admin"
    assert result["status"] == "FAILED"


def test_parse_invalid_log():

    line = "Invalid log format"

    result = parse_log_line(line)

    assert result is None