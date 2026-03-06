import json
from datetime import datetime
from pathlib import Path
from src.config import LOCATION_DATA

BASE_DIR = Path(__file__).parent

def add_record_from_json(city_name, weather_data, timezone_map):
    record_dict = {'city_name': city_name}

    record_dict['data_timestamp'] = datetime.fromtimestamp(weather_data['dt']).strftime('%Y-%m-%d %H:%M:%S')
    record_dict['data_timezone'] = timezone_map.get(city_name, 'UTC')
    record_dict['temperature'] = weather_data['temp']
    record_dict['humidity'] = weather_data['humidity']
    record_dict['wind_speed'] = weather_data['wind_speed']

    descriptions = [weather['description'] for weather in weather_data['weather']]
    record_dict['description'] = ', '.join(descriptions)

    return record_dict

def transform_data():
    with open(BASE_DIR / 'data.json','r') as file:
        all_weather_data = json.load(file)

    timezone_map = {loc['name']: loc['timezone'] for loc in LOCATION_DATA}

    all_weather_data = [add_record_from_json(key, value['current'], timezone_map) for key, value in all_weather_data.items()]

    with open(BASE_DIR / 'data.json','w') as file:
        json.dump(all_weather_data, file, indent=4)