import requests
from bs4 import BeautifulSoup
from datetime import datetime

def get_weather_data(city):
    
    API_KEY = "84053cd0365d829a55b7e8de99f48ab3"
    
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    response = requests.get(url)
    data = response.json()
    
    if data["cod"] != 200:
        print("City not found!")
        return "0°C", "Unknown", datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    temperature = str(data["main"]["temp"]) + "°C"
    condition = data["weather"][0]["main"]
    current_time = datetime.now().strftime("%Y-%m-%d  %H:%M:%S")

    return temperature, condition, current_time
    
    