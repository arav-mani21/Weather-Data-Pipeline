import json
import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).parent

API_ENDPOINT = "https://api.openweathermap.org/data/3.0/onecall"
POSTGRES_HOST = "weather-db"
POSTGRES_DB = "weather_data"

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("API_KEY")
POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PW = os.getenv("POSTGRES_PW")

with open(BASE_DIR / 'locations.json','r') as file:
     LOCATION_DATA = json.load(file)