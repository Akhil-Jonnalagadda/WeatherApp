import requests
import sys


def get_weather(city):
    try:
        # Step 1: Convert city name to latitude & longitude
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
        geo_response = requests.get(geo_url).json()

        if "results" not in geo_response:
            print("City not found.")
            return

        lat = geo_response["results"][0]["latitude"]
        lon = geo_response["results"][0]["longitude"]

        # Step 2: Fetch weather using lat & lon
        weather_url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={lat}&longitude={lon}&current_weather=true"
        )
        weather_response = requests.get(weather_url).json()

        weather = weather_response["current_weather"]

        print(f"\nWeather in {city.capitalize()}:")
        print(f"Temperature: {weather['temperature']}°C")
        print(f"Windspeed : {weather['windspeed']} km/h")
        print(f"Condition : {weather['weathercode']}")
    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    # Accept city from command-line args, or fall back to interactive input
    if len(sys.argv) > 1:
        city = " ".join(sys.argv[1:])
    else:
        city = input("Enter city name: ")

    get_weather(city)
