
import requests

# API URLs
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

print("===== WEATHER APP =====")

# Get city name
city = input("Enter city name: ")

try:
    # Step 1: Get city coordinates
    geo_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    geo_response = requests.get(
        GEO_URL,
        params=geo_params,
        timeout=10
    )

    geo_response.raise_for_status()

    geo_data = geo_response.json()

    # Check if city exists
    if "results" not in geo_data:
        print("City not found!")
    
    else:
        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]
        country = location.get("country", "Unknown")

        # Step 2: Fetch weather information
        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "wind_speed_10m"
            ]
        }

        weather_response = requests.get(
            WEATHER_URL,
            params=weather_params,
            timeout=10
        )

        weather_response.raise_for_status()

        weather_data = weather_response.json()

        # Step 3: Extract current weather
        current = weather_data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        feels_like = current["apparent_temperature"]
        wind_speed = current["wind_speed_10m"]

        # Step 4: Display weather information
        print("\n===== WEATHER REPORT =====")
        print(f"City: {city_name}, {country}")
        print(f"Temperature: {temperature} °C")
        print(f"Humidity: {humidity}%")
        print(f"Feels Like: {feels_like} °C")
        print(f"Wind Speed: {wind_speed} km/h")
        print(f"Last Updated: {current['time']}")

except requests.exceptions.Timeout:
    print("Request timed out. Please try again.")

except requests.exceptions.ConnectionError:
    print("Network error. Check your internet connection.")

except requests.exceptions.HTTPError as error:
    print("API error:", error)

except requests.exceptions.RequestException as error:
    print("Something went wrong:", error)

except (KeyError, IndexError, TypeError):
    print("Unable to process weather data.")
