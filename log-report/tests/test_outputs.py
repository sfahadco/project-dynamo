from pathlib import Path
import json

def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"

def test_total_requests_should_be_six():
    """Validate that total number of requests count equals 6"""
    path = Path("/app/report.json")
    data = json.loads(path.read_text())

    assert data["total_requests"] == 6

def test_unique_ips_should_be_three():
    """Validate that unique IP count equals 3"""
    path = Path("/app/report.json")
    data = json.loads(path.read_text())

    assert data["unique_ips"] == 3

def test_top_path_should_be_index():
    """Validate that most visited page is /index.html"""
    path = Path("/app/report.json")
    data = json.loads(path.read_text())

    assert data["top_path"] == "/index.html"

