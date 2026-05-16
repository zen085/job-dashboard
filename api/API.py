import requests
from decouple  import config

API_URL = config("API_URL")

def fetch_jobs():
    response = requests.get(API_URL)

    if response.status_code != 200:
        return []

    data = response.json()
    return data.get("jobs", [])