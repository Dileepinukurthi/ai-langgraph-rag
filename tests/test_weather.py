# tests/test_weather.py
from app.weather import get_weather

def test_weather_with_mock(monkeypatch):
    class MockResponse:
        status_code = 200  # ✅ REQUIRED

        def json(self):
            return {
                "main": {"temp": 30},
                "weather": [{"description": "clear sky"}]
            }

        def raise_for_status(self):
            pass

    def mock_get(*args, **kwargs):
        return MockResponse()

    monkeypatch.setattr("requests.get", mock_get)

    result = get_weather("London")

    assert "30" in result
    assert "clear sky" in result
