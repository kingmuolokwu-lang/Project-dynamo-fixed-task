import json
from pathlib import Path

def test_artifact_exists():
    """
    The agent must produce a valid JSON report file at /app/output.json.
    """
    output_path = Path("/app/output.json")
    assert output_path.exists(), "/app/output.json not found"
    data = json.loads(output_path.read_text())
    assert isinstance(data, dict), "Output must be a valid JSON object"

def test_total_requests_value():
    """
    The agent must correctly count the total number of requests.
    """
    output_path = Path("/app/output.json")
    data = json.loads(output_path.read_text())
    assert "total_requests" in data, "Missing 'total_requests' key"
    assert isinstance(data["total_requests"], int), "'total_requests' must be an integer"

def test_unique_clients_value():
    """
    The agent must correctly identify the unique clients (IPs) involved.
    """
    output_path = Path("/app/output.json")
    data = json.loads(output_path.read_text())
    assert "unique_clients" in data, "Missing 'unique_clients' key"
    assert isinstance(data["unique_clients"], int), "'unique_clients' must be an integer"

def test_top_pages_value():
    """
    The agent must correctly identify the top 3 most popular pages.
    """
    output_path = Path("/app/output.json")
    data = json.loads(output_path.read_text())
    assert "top_pages" in data, "Missing 'top_pages' key"
    assert isinstance(data["top_pages"], list), "'top_pages' must be a list"
    
    if len(data["top_pages"]) > 0:
        assert "page" in data["top_pages"][0], "Each page object must have a 'page' key"
        assert "requests" in data["top_pages"][0], "Each page object must have a 'requests' key"