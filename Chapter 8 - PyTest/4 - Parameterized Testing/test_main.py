from main import weather_check
import pytest

@pytest.mark.parametrize("temp,expected", [
    (-5, "It's freezing outside!"),
    (10, "It's a bit chilly."),
    (20, "The weather is pleasant."),
    (30, "It's hot outside!")
])
# Test cases for weather_check function
def test_weather_check(temp,expected):
    assert weather_check(temp) == expected


if __name__ == "__main__":
    test_weather_check()