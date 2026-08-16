import requests
import os
from dotenv import load_dotenv

load_dotenv()

city = input("cityname :")
raw_list = city.split(",")

cleaned_city = []
for city in raw_list:
    cleaned_city.append(city.strip())

API_KEY = os.getenv("weather_api_key")
# print("Loaded API Key:", API_KEY)
# base url
url = "https://api.openweathermap.org/data/2.5/weather"

# define params
for city in cleaned_city:
    params = {
        "q": f"{city},IN",
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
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
        lan = data["coord"]["lat"]
       
        print(f"\nWeather in {city_name}:")
        print(f"- Temperature: {temp}°C")
        print(f"- Condition: {condition}")
        print(f"- Humidity: {humidity}%")
        print(f"- visiability: {visibility}")
        print(f"- windspeed:{wind_speed}")
        print(f"- countary:{country}")
        print(f"- longitude{lon}")
        print(f"-latitude:{lan}")
    else:
        print(f"Error fetching data. Status Code: {response.status_code}")