import requests

city = input("Enter City Name: ")

# Get Latitude and Longitude
geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

geo = requests.get(geo_url).json()

if "results" not in geo:
    print("City Not Found!")
    exit()

result = geo["results"][0]

lat = result["latitude"]
lon = result["longitude"]
country = result["country"]

# Weather API
weather_url = (
    f"https://api.open-meteo.com/v1/forecast?"
    f"latitude={lat}&longitude={lon}"
    f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    f"&daily=sunrise,sunset"
    f"&timezone=auto"
)

weather = requests.get(weather_url).json()

current = weather["current"]
daily = weather["daily"]

print("\n===== WEATHER REPORT =====")
print("City        :", city.title())
print("Country     :", country)
print("Temperature :", current["temperature_2m"], "°C")
print("Humidity    :", current["relative_humidity_2m"], "%")
print("Wind Speed  :", current["wind_speed_10m"], "km/h")
print("Sunrise     :", daily["sunrise"][0])
print("Sunset      :", daily["sunset"][0])