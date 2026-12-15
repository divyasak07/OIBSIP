:::writing{variant="document" id="63822"}
# 🌦️ Weather App

## Project Overview
The Weather App is a Python-based application that fetches real-time weather information for a user-specified city or ZIP code using the OpenWeatherMap API.

It provides important weather details such as temperature, humidity, weather conditions and wind speed.

## Objectives
- Fetch real-time weather information.
- Understand API integration using Python.
- Process JSON responses.
- Handle errors and invalid user inputs.
- Display weather information in an understandable format.

## Technologies Used
- Python
- Requests Library
- JSON
- OpenWeatherMap API

## Features
- Search weather by city name.
- Search weather by ZIP code.
- Display temperature in Celsius and Fahrenheit.
- Show humidity percentage.
- Display weather conditions.
- Show wind speed.
- Handle invalid city names.
- Handle API and network errors.

## API Used
OpenWeatherMap API

Website: https://openweathermap.org/

## Installation

1. Clone or download this repository.
2. Install Python.
3. Install the required library:

```bash
pip install -r requirements.txt
```

4. Register on OpenWeatherMap and generate an API key.
5. Add your API key to `weather_app.py`.

## How to Run

```bash
python weather_app.py
```

Enter a city name or ZIP code to view the current weather information.

## Project Structure

```text
Weather_App/
│
├── weather_app.py
├── requirements.txt
└── README.md
```

## Learning Outcomes
- Python programming fundamentals.
- Working with external APIs.
- Sending HTTP requests.
- Understanding JSON data.
- Exception handling.
- User input validation.

## Future Improvements
- Develop a graphical user interface using Tkinter.
- Add weather icons.
- Display hourly and 5-day forecasts.
- Add Celsius/Fahrenheit toggle.
- Implement automatic location detection.

## Author
Divya Sakre

## Disclaimer
This project is developed for educational and internship purposes. Weather information is retrieved from the OpenWeatherMap API.

---
⭐ If you find this project useful, feel free to explore and improve it!
:::