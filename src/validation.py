import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent

def find_missing_fields(weather_data):
    fields = ['dt','temp', 'humidity', 'wind_speed', 'weather']
    missing_fields = []
    for data in weather_data.values():
        for field in fields:
            try:
                data['current'][field]
                if field == 'weather':
                    for item in data['current'][field]:
                        item['description']
            except KeyError:
                missing_fields.append(field)
    return missing_fields

def check_values(weather_data):
    incorrect_values = []
    for data in weather_data.values():
        current_weather = data['current']

        current_dt = datetime.fromtimestamp(current_weather['dt'])
        if current_dt.date() != datetime.now().date():
            incorrect_values.append('dt')

        current_temp = current_weather['temp']
        if current_temp < -100 or current_temp > 140:
            incorrect_values.append('temp')

        current_humidity = current_weather['humidity']
        if current_humidity < 0 or current_humidity > 100:
            incorrect_values.append('humidity')
        
        current_wind_speed = current_weather['wind_speed']
        if current_wind_speed < 0:
            incorrect_values.append('wind_speed')
        
    return incorrect_values

def validate_data():
    with open(BASE_DIR / 'data.json', 'r') as file:
        all_weather_data = json.load(file)

    missing_fields = find_missing_fields(all_weather_data)
    incorrect_values = check_values(all_weather_data)
    if missing_fields:
        print(f'error: following fields not found:\n{missing_fields}')
        exit()
    if incorrect_values:
        print(f'error: inaccurate values found in fields listed below:\n{missing_fields}')
        exit()
    
    with open(BASE_DIR / 'data.json','w') as file:
        json.dump(all_weather_data, file, indent=4)