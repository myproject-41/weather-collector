import requests
import os
from dotenv import load_dotenv
load_dotenv()
city = input("Entercity name: ")
url = "https://api.openweathermap.org/data/2.5/weather"
API_KEY = os.getenv("weather_api_key")

params={
    "q":f"{city},IN",
    "appid":API_KEY,
    "units":"metric"
}

response = requests.get(url, params=params)
if response.status_code == 200:
    data = response.json()
    city_name = data["name"]
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"].title()
    visibility = data["visibility"]
    wind_speed = data["wind"]["speed"]
    country = data["sys"]["country"]
    lon = data["coord"]["lon"]
    lat = data["coord"]["lat"]

    print(f"\nWeather in {city_name}:")
    print(f"- Temperature: {temp}°C")
    print(f"- Condition: {condition}")
    print(f"- Humidity: {humidity}%")
    print(f"- Visibility: {visibility} meters")
    print(f"- Wind Speed: {wind_speed} m/s")
    print(f"- Country: {country}")
    print(f"- Longitude: {lon}")
    print(f"- Latitude: {lat}")

else:
    print(f"Error fetching data. Status Code: {response.status_code}")