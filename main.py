import requests
from rich import print
from datetime import datetime
now = datetime.now()

print("Welcome to my Weather App!")

def display_current_weather(city):
    api_key = "53dc930b6oadb40e7f859b99et023980"
    api_url = f"https://api.shecodes.io/weather/v1/current?query={city}&key={api_key}"
    get_request = requests.get(api_url)
    response = get_request.json()
    current_temperature = response['temperature']['current']

    print(f"The temperature in {city.capitalize()} is {round(current_temperature)}ºC")


def display_forecast(city):
    api_key = "53dc930b6oadb40e7f859b99et023980"
    forecast_api_url = f"https://api.shecodes.io/weather/v1/forecast?query={city}&key={api_key}"
    get_request = requests.get(forecast_api_url)
    response = get_request.json()
    #print(response)

    print("Forecast: ")
    for day in response['daily']:
        timestamp = day['time']
        date = datetime.fromtimestamp(timestamp)
        formatted_timestamp = date.strftime("%A")
        temperature = day['temperature']['day']
        print(f"{formatted_timestamp}: {round(temperature)}ºC")


city = input("Enter a city: ").strip()

if city:
    display_current_weather(city)
    display_forecast(city)
else:
    print("Please enter a valid city.")


print("This app was coded by Justine Yglesias")