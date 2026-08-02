import os
import requests

def get_api_client_url(endpoint):
    base_url = os.environ.get("API_BASE_URL", "https://prod.example.com")
    return f"{base_url}/{endpoint}"

def fetch_resource(endpoint):
    url = get_api_client_url(endpoint)
    response = requests.get(url)
    return response.json()