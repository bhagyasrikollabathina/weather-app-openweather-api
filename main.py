
import os
import requests
from dotenv import load_dotenv
from datetime import datetime
from collections import defaultdict
import time

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5"

# Store recently fetched results
weather_cache = {}
CACHE_TIME = 600


# Fetch data from the weather API
def fetch_data(endpoint, city):

    url = f"{BASE_URL}/{endpoint}"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(
        url,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    return response.json()


# Get current weather
def get_weather(city):

    city_key = city.lower()

    if city_key in weather_cache:
        saved_time, saved_data = weather_cache[city_key]

        if time.time() - saved_time < CACHE_TIME:
            print("\nShowing cached weather information.")
            return saved_data

    try:
        current = fetch_data("weather", city)
        forecast = fetch_data("forecast", city)

        result = {
            "current": current,
            "forecast": forecast
        }

        weather_cache[city_key] = (time.time(), result)

        return result

    except requests.exceptions.HTTPError as error:

        if error.response is not None:

            if error.response.status_code == 404:
                print("City not found. Please check the spelling.")

            elif error.response.status_code == 401:
                print("Invalid API key or key not activated yet.")

            else:
                print("API error:", error.response.status_code)

        return None

    except requests.exceptions.RequestException:
        print("Network problem. Check your internet connection.")
        return None


# Display current weather
def show_weather(data):

    current = data["current"]

    print("\n========== CURRENT WEATHER ==========")

    print("City:", current.get("name", "Unknown"))

    print("Temperature:",
          current.get("main", {}).get("temp", "N/A"), "°C")

    print("Humidity:",
          current.get("main", {}).get("humidity", "N/A"), "%")

    print("Weather:",
          current.get("weather", [{}])[0].get(
              "description", "N/A"
          ))

    print("Wind Speed:",
          current.get("wind", {}).get("speed", "N/A"), "m/s")


# Display five-day forecast
def show_forecast(data):

    forecast = data["forecast"]

    daily_data = defaultdict(list)

    for item in forecast.get("list", []):

        date = item["dt_txt"][:10]
        daily_data[date].append(item)

    print("\n========== FIVE DAY FORECAST ==========")

    shown = 0

    for date, entries in sorted(daily_data.items()):

        # Select forecast closest to midday
        selected = min(
            entries,
            key=lambda x: abs(
                int(x["dt_txt"][11:13]) - 12
            )
        )

        temperature = selected["main"]["temp"]

        description = selected["weather"][0]["description"]

        print(
            f"{date} | {temperature:.1f}°C | {description}"
        )

        shown += 1

        if shown == 5:
            break


# Main application
def main():

    if not API_KEY:
        print("API key missing! Add OPENWEATHER_KEY to your .env file.")
        return

    print("====================================")
    print("       LIVE WEATHER APPLICATION")
    print("====================================")

    while True:

        city = input(
            "\nEnter city name (or type quit): "
        ).strip()

        if city.lower() == "quit":
            print("Thank you for using Weather App!")
            break

        if not city:
            print("Please enter a city name.")
            continue

        data = get_weather(city)

        if data:
            show_weather(data)
            show_forecast(data)


if __name__ == "__main__":
    main()
