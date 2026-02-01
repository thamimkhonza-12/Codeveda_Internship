import requests

API_KEY = "f64e18767ec20705fcd129d682729a44"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code != 200:
            print("❌ Failed to fetch weather data. Check the city name.")
            return

        data = response.json()

        weather_info = {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "description": data["weather"][0]["description"]
        }

        print("\n🌤 Weather Information")
        print(f"City: {weather_info['city']}")
        print(f"Temperature: {weather_info['temperature']}°C")
        print(f"Humidity: {weather_info['humidity']}%")
        print(f"Condition: {weather_info['description'].title()}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
    except KeyError:
        print("❌ Unexpected response format.")


def main():
    city = input("Enter city name: ")
    get_weather(city)


if __name__ == "__main__":
    main()
