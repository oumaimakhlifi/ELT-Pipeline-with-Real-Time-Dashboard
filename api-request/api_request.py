import requests
api_key="6a15083cc980a956895d462e806d6098"

api_url=f"https://api.weatherstack.com/current?access_key={api_key}&query=Tunisia"
def fetch_data():
    try:
        print("fetching Weather data form Weather API ...")
        response = requests.get(api_url)
        response.raise_for_status()
        print("API response received successfully")
        print(response.json())
        return response.json()

    except requests.exceptions.RequestExceptions as e:
        print(f"Error {e}")
        raise

def mock_fetch_data():
    return {'request': {'type': 'City', 'query': 'Tunis, Tunisia', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'Tunis', 'country': 'Tunisia', 'region': 'Gabes', 'lat': '36.803', 'lon': '10.180', 'timezone_id': 'Africa/Tunis', 'localtime': '2026-02-12 15:20', 'localtime_epoch': 1770909600, 'utc_offset': '1.0'}, 'current': {'observation_time': '02:20 PM', 'temperature': 19, 'weather_code': 116, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0002_sunny_intervals.png'], 'weather_descriptions': ['Squalls'], 'astro': {'sunrise': '07:11 AM', 'sunset': '05:56 PM', 'moonrise': '03:48 AM', 'moonset': '12:55 PM', 'moon_phase': 'Waning Crescent', 'moon_illumination': 28}, 'air_quality': {'co': '125.85', 'no2': '2.15', 'o3': '81', 'so2': '2.55', 'pm2_5': '5.75', 'pm10': '14.75', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 47, 'wind_degree': 289, 'wind_dir': 'WNW', 'pressure': 1002, 'precip': 0, 'humidity': 52, 'cloudcover': 37, 'feelslike': 19, 'uv_index': 2, 'visibility': 10, 'is_day': 'yes'}}