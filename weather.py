import requests
import pandas as pd
import os
from datetime import datetime
import time

API_KEY = "e7e70d0df7c4029f31555327e2892933"

countries = [
    {"country": "Iran", "city": "Tehran", "lat": 35.6892, "lon": 51.3890},
    {"country": "France", "city": "Paris", "lat": 48.8566, "lon": 2.3522},
    {"country": "USA", "city": "Washington", "lat": 38.9072, "lon": -77.0369},
    {"country": "Japan", "city": "Tokyo", "lat": 35.6895, "lon": 139.6917},
    {"country": "Brazil", "city": "Brasilia", "lat": -15.8267, "lon": -47.9218},
    {"country": "Germany", "city": "Berlin", "lat": 52.52, "lon": 13.405},
    {"country": "Canada", "city": "Ottawa", "lat": 45.4215, "lon": -75.6972},
    {"country": "Australia", "city": "Canberra", "lat": -35.2809, "lon": 149.13},
    {"country": "India", "city": "New Delhi", "lat": 28.6139, "lon": 77.209},
    {"country": "Italy", "city": "Rome", "lat": 41.9028, "lon": 12.4964},
    {"country": "Spain", "city": "Madrid", "lat": 40.4168, "lon": -3.7038},
    {"country": "Russia", "city": "Moscow", "lat": 55.7558, "lon": 37.6173},
    {"country": "China", "city": "Beijing", "lat": 39.9042, "lon": 116.4074},
    {"country": "Mexico", "city": "Mexico City", "lat": 19.4326, "lon": -99.1332},
    {"country": "Egypt", "city": "Cairo", "lat": 30.0444, "lon": 31.2357},
    {"country": "South Korea", "city": "Seoul", "lat": 37.5665, "lon": 126.978},
    {"country": "Turkey", "city": "Ankara", "lat": 39.9334, "lon": 32.8597},
    {"country": "Argentina", "city": "Buenos Aires", "lat": -34.6037, "lon": -58.3816},
    {"country": "South Africa", "city": "Pretoria", "lat": -25.7479, "lon": 28.2293},
    {"country": "Norway", "city": "Oslo", "lat": 59.9139, "lon": 10.7522},
]

records = []

for item in countries:
    print(f"{item['country']} - {item['city']}")
    
    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {"lat": item["lat"], "lon": item["lon"], "units": "metric", "appid": API_KEY}
    
    try:
        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        print(f"{item['country']}: {e}")
        continue

    if "list" not in data:
        print(f"{item['country']}")
        continue

    daily_data = {}
    for entry in data["list"]:
        date = pd.to_datetime(entry["dt"], unit="s").date()
        if date not in daily_data:
            daily_data[date] = {"temps": [], "humidity": [], "wind": [], "rain": []}
        daily_data[date]["temps"].append(entry["main"]["temp"])
        daily_data[date]["humidity"].append(entry["main"]["humidity"])
        daily_data[date]["wind"].append(entry["wind"]["speed"])
        daily_data[date]["rain"].append(entry.get("rain", {}).get("3h", 0))

    for i, day in enumerate(sorted(daily_data.keys())):
        if i >= 7:
            break
        day_data = daily_data[day]
        records.append({
            "کشور": item["country"],
            "شهر": item["city"],
            "تاریخ": day,
            "بیشینه (°C)": max(day_data["temps"]),
            "کمینه (°C)": min(day_data["temps"]),
            "رطوبت (%)": round(sum(day_data["humidity"]) / len(day_data["humidity"]), 1),
            "سرعت باد (m/s)": round(sum(day_data["wind"]) / len(day_data["wind"]), 1),
            "بارش (mm)": round(sum(day_data["rain"]), 1)
        })

    time.sleep(1)

df = pd.DataFrame(records)

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_path = os.path.join(desktop, "world_forecast_7days.xlsx")

df.to_excel(file_path, index=False)
print(f": {file_path}")