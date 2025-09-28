"""
API Client module for making external API calls
Contains classes for different API services
"""

import requests
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class APIClient:
    """Base class for API clients"""
    
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Dict[Any, Any]:
        """Make HTTP request with error handling"""
        url = f"{self.base_url}{endpoint}"
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                timeout=self.timeout,
                **kwargs
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {str(e)}")
            raise Exception(f"API request failed: {str(e)}")

class WeatherAPI(APIClient):
    """Client for OpenWeatherMap API"""
    
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("http://api.openweathermap.org/data/2.5")
        # For demo purposes, we'll use a mock response
        # In production, you'd need a real API key
        self.api_key = api_key or "demo_key"
    
    def get_weather(self, city: str) -> Dict[str, Any]:
        """Get weather data for a city"""
        # For demo purposes, return mock data
        # In production, uncomment the real API call below
        
        # Real API call (requires valid API key):
        # params = {
        #     'q': city,
        #     'appid': self.api_key,
        #     'units': 'metric'
        # }
        # return self._make_request('GET', '/weather', params=params)
        
        # Mock response for demo
        return {
            "name": city.title(),
            "main": {
                "temp": 22.5,
                "feels_like": 24.1,
                "humidity": 65,
                "pressure": 1013
            },
            "weather": [
                {
                    "main": "Clear",
                    "description": "clear sky",
                    "icon": "01d"
                }
            ],
            "wind": {
                "speed": 3.2
            },
            "sys": {
                "country": "Demo"
            }
        }

class JokesAPI(APIClient):
    """Client for JokesAPI"""
    
    def __init__(self):
        super().__init__("https://v2.jokeapi.dev/joke")
    
    def get_random_joke(self) -> Dict[str, Any]:
        """Get a random joke"""
        try:
            # Try to get a real joke from the API
            params = {
                'blacklistFlags': 'nsfw,religious,political,racist,sexist,explicit'
            }
            return self._make_request('GET', '/Any', params=params)
        except Exception:
            # Fallback to mock data if API is unavailable
            return {
                "type": "single",
                "joke": "Why don't scientists trust atoms? Because they make up everything!",
                "category": "Programming",
                "id": 1
            }

class CatFactsAPI(APIClient):
    """Client for Cat Facts API"""
    
    def __init__(self):
        super().__init__("https://catfact.ninja")
    
    def get_random_fact(self) -> Dict[str, Any]:
        """Get a random cat fact"""
        try:
            # Try to get a real fact from the API
            return self._make_request('GET', '/fact')
        except Exception:
            # Fallback to mock data if API is unavailable
            return {
                "fact": "Cats have over 20 muscles that control their ears.",
                "length": 48
            }

class QuoteAPI(APIClient):
    """Client for Quote API"""
    
    def __init__(self):
        super().__init__("https://api.quotable.io")
    
    def get_random_quote(self) -> Dict[str, Any]:
        """Get a random inspirational quote"""
        try:
            return self._make_request('GET', '/random')
        except Exception:
            # Fallback to mock data if API is unavailable
            return {
                "content": "The only way to do great work is to love what you do.",
                "author": "Steve Jobs",
                "tags": ["motivational", "work"]
            }