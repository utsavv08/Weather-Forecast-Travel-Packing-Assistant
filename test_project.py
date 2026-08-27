import pytest
import project
from unittest.mock import patch

def test_get_temperature_category():
    assert project.get_temperature_category(5) == "cold"
    assert project.get_temperature_category(15) == "moderate"
    assert project.get_temperature_category(25) == "hot"

def test_load_rules():
    rules = project.load_rules("rules.json")
    assert rules is not None
    assert "temperature_rules" in rules

@patch("project.requests.get")
def test_fetch_weather(mock_get):
    mock_response = mock_get.return_value
    mock_response.status_code = 200
    mock_response.json.return_value = {"main": {"temp": 18.0}}

    temp = project.fetch_weather("London", "fake_key")
    assert temp == 18.0
