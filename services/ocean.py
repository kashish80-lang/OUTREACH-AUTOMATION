import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OCEAN_API_KEY")

def get_similar_companies(domain):

    # TEMPORARY MOCK DATA
    # Replace with real API later

    return [
        "notion.so",
        "slack.com",
        "airtable.com"
    ]