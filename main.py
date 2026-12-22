import requests
from rich import print
from datetime import datetime

def welcome_message():
    print("\n[yellow bold]Welcome to my Weather App![/yellow bold] \n")


def display_temperature(day, temperature, unit="C"):
    print(f"[blue]{day}[/blue]: {round(temperature)}°{unit}")


def display_current_weather(city):
    api_key = "53dc930b6oadb40e7f859b99et023980"
    api_url = f"https://api.shecodes.io/weather/v1/current?query={city}&key={api_key}"
    get_request = requests.get(api_url)
    current_data = get_request.json()
    current_temperature = current_data['temperature']['current']

    display_temperature("Today", round(current_temperature))

def display_forecast(city):
    print("\n[bold yellow]Forecast: [/bold yellow]")
    api_key = "53dc930b6oadb40e7f859b99et023980"
    forecast_url = f"https://api.shecodes.io/weather/v1/forecast?query={city}&key={api_key}"
    get_request = requests.get(forecast_url)
    forecast_data = get_request.json()
    
    for day in forecast_data['daily']:
        timestamp = day['time']
        weekday = datetime.fromtimestamp(timestamp)
        formatted_weekday = weekday.strftime("%A")
        forecast_temperature = day['temperature']['day']

        if weekday.date() != datetime.today().date():
            display_temperature(formatted_weekday, round(forecast_temperature))


def credits():
    print("\n[yellow]This app was coded by Justine Yglesias[/yellow]")



welcome_message()

city = input("Enter a city: ").capitalize().strip()

if city:
    display_current_weather(city)
    display_forecast(city)
    credits()
else:
    print("Enter a valid city.")