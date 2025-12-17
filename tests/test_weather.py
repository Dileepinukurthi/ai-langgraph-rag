from app.weather import get_weather

def test_weather():
    result = get_weather("London")
    assert "Weather in" in result
