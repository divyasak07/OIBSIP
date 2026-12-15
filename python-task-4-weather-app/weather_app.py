
import requests
import json

# OpenWeatherMap API key
API_KEY = "81895f924d89d30967076bbdd856032e"

# API URL
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):

    # Validate input
    if not city.strip():
        print("\nError: City name cannot be empty!")
        return

    # API parameters
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        print("\nFetching weather information...")

        # Send API request
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=10
        )

        # Handle API errors
        if response.status_code == 401:
            print("\nError: Invalid API key.")
            return

        elif response.status_code == 404:
            print("\nError: City not found. Please check the name.")
            return

        elif response.status_code != 200:
            print("\nError: Unable to fetch weather data.")
            return

        # Convert response into JSON
        weather_data = response.json()

        # Extract weather information
        city_name = weather_data["name"]
        country = weather_data["sys"]["country"]

        temperature_c = weather_data["main"]["temp"]
        temperature_f = (temperature_c * 9/5) + 32

        humidity = weather_data["main"]["humidity"]

        condition = weather_data["weather"][0]["main"]
        description = weather_data["weather"][0]["description"]

        wind_speed = weather_data["wind"]["speed"]

        # Display results
        print("\n" + "=" * 40)
        print("         WEATHER REPORT")
        print("=" * 40)

        print(f"Location       : {city_name}, {country}")
        print(f"Temperature    : {temperature_c:.2f} °C")
        print(f"Temperature    : {temperature_f:.2f} °F")
        print(f"Humidity       : {humidity}%")
        print(f"Condition      : {condition}")
        print(f"Description    : {description.title()}")
        print(f"Wind Speed     : {wind_speed} m/s")

        print("=" * 40)

    except requests.exceptions.Timeout:
        print("\nError: Request timed out. Try again.")

    except requests.exceptions.ConnectionError:
        print("\nError: Please check your internet connection.")

    except requests.exceptions.RequestException:
        print("\nError: Something went wrong with the API request.")

    except (KeyError, ValueError, json.JSONDecodeError):
        print("\nError: Unable to process weather information.")

# Main program
def main():

    print("=" * 40)
    print("          WEATHER APP")
    print("=" * 40)

    while True:

        city = input("\nEnter city name or ZIP code (or 'exit'): ")

        if city.strip().lower() == "exit":
            print("\nThank you for using Weather App!")
            break

        get_weather(city)

if __name__ == "__main__":
    main()