# weather_client.py
import requests
import time
import random
from config import get_secret, validate_secrets

validate_secrets(["OPENWEATHER_API_KEY"])
WEATHER_API_KEY = get_secret("OPENWEATHER_API_KEY")

def make_request(url, params=None, retries=3, delay=1):
    for attempt in range(retries):
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            if response.status_code == 429:
                retry_after = int(response.headers.get("Retry-After", delay))
                print(f"Rate limited. Waiting {retry_after}s...")
                time.sleep(retry_after)
            else:
                raise
        except requests.exceptions.ConnectionError:
            print(f"Connection error on attempt {attempt + 1}")
            if attempt < retries - 1:
                time.sleep(delay + random.uniform(0, 1))
                delay *= 2
        except requests.exceptions.Timeout:
            print(f"Timeout on attempt {attempt + 1}")
            if attempt < retries - 1:
                time.sleep(delay + random.uniform(0, 1))
                delay *= 2
    raise Exception(f"All {retries} attempts failed for {url}")

def get_weather(city):
    # calls OpenWeather API
    # returns dict with city, country, temp, feels_like, 
    # humidity, description, wind_speed
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric"  # celsius. Use "imperial" for fahrenheit
    }

    weather_data = make_request(url=url, params=params)

    weather_specifics = {
    "city": weather_data['name'],
    "country": weather_data['sys']['country'],
    "temp": weather_data['main']['temp'],
    "feels_like": weather_data['main']['feels_like'],
    "humidity": weather_data['main']['humidity'],
    "description": weather_data['weather'][0]['description'],
    "wind_speed": weather_data['wind']['speed']
    }

    return weather_specifics