import requests
from rich import print
from datetime import datetime

print("Welcome to my Weather App!")

def display_current_weather(city):
    api_key = "53dc930b6oadb40e7f859b99et023980"
    api_url = f"https://api.shecodes.io/weather/v1/current?query={city}&key={api_key}"
    get_request = requests.get(api_url)
    current_data = get_request.json()
    current_temperature = current_data['temperature']['current']

    print(f"The temperature in {city} is {round(current_temperature)}°C")

def display_forecast(city):
    print("Forecast: ")
    api_key = "53dc930b6oadb40e7f859b99et023980"
    forecast_url = f"https://api.shecodes.io/weather/v1/forecast?query={city}&key={api_key}"
    get_request = requests.get(forecast_url)
    forecast_data = get_request.json()
    
    for day in forecast_data['daily']:
        timestamp = day['time']
        weekday = datetime.fromtimestamp(timestamp)
        formatted_weekday = weekday.strftime("%A")
        forecast_temperature = day['temperature']['day']
        print(f"{formatted_weekday}: {round(forecast_temperature)}ºC")


city = input("Enter a city: ").capitalize().strip()
if city:
    display_current_weather(city)
    display_forecast(city)
else:
    print("Enter a valid city.")


print("This app was coded by Justine Yglesias")