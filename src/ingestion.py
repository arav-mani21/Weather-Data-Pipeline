import requests
import json
from src.config import API_ENDPOINT, API_KEY, LOCATION_DATA
from pathlib import Path

BASE_DIR = Path(__file__).parent

def get_weather_data(lat, lon):
    payload = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "exclude": "minutely,hourly,daily,alerts",
        "units": "imperial"
    }
    r = requests.get(API_ENDPOINT, params=payload)
    if r:
        return r.json()
    else:
        return f'error: non-successful status code {r.status_code}'

def ingest_data():
    all_weather_data = {loc['name']: get_weather_data(loc['lat'], loc['lon']) for loc in LOCATION_DATA}

    with open(BASE_DIR / 'data.json','w') as file:
        json.dump(all_weather_data, file, indent=4)