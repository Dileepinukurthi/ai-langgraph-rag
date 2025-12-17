import requests
from app.config import WEATHER_API_KEY

def get_weather(city: str):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={WEATHER_API_KEY}&units=metric"
    )
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    return f"Weather in {city}: {data['main']['temp']}°C, {data['weather'][0]['description']}"
