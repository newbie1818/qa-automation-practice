import pytest
import requests
from fetch_resource_uses_test_env import get_api_client_url
from fetch_resource_uses_test_env import fetch_resource


class MockResponse:
    def json(self):
        return {"ok": True}

def test_fetch_resource(monkeypatch):
    def mock_get(*args,**kwargs):
        return MockResponse()

    monkeypatch.setattr(requests,"get", mock_get)
    monkeypatch.setenv("API_BASE_URL", "https://test.example.com")

    result = fetch_resource("users")
    assert result ["ok"] == True





