# Weather App with Live OpenWeather API

## Project Description
A Python application that retrieves real-time weather information and five-day forecasts using the OpenWeather API.

## Features
- Search weather by city name.
- Display temperature in Celsius.
- Display humidity and wind speed.
- Show weather descriptions.
- Display five-day forecasts.
- Handle invalid city names and network errors.
- Cache weather results for 10 minutes.

## Technologies Used
- Python 3
- Requests
- Python-dotenv
- OpenWeather API
- JSON

## Installation
Install the required libraries:

`pip install requests python-dotenv`

## API Key Setup
1. Create a free OpenWeather account.
2. Generate an API key.
3. Create a `.env` file.
4. Add `OPENWEATHER_KEY=your_api_key`.
5. Never upload `.env` to GitHub.

## How to Run
Execute:

`python main.py`

Enter a city name to view its weather.

## Security
The API key is stored in an environment file and excluded from Git using `.gitignore`.
