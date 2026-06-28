import requests
from typing import Dict, Any, List

class APIFootballClient:
    """Cliente HTTP puro para API-Football."""
    BASE_URL = "https://v3.football.api-sports.io"

    def __init__(self, api_key: str):
        self.headers = {
            "x-rapidapi-key": api_key,
            "x-rapidapi-host": "v3.football.api-sports.io"
        }

    def get_leagues(self, country: str = "Mexico") -> List[Dict[str, Any]]:
        """Extrae la información de las ligas desde la API."""
        url = f"{self.BASE_URL}/leagues"
        params = {"country": country}
        
        print(f"Haciendo petición a la API para ligas de {country}...")
        response = requests.get(url, headers=self.headers, params=params)
        
        # Lanza una excepción si la API devuelve error (ej. 401 Unauthorized, 404 Not Found)
        response.raise_for_status()
        
        # Retorna solo la lista de datos, filtrando la metadata de la respuesta
        return response.json().get("response", [])