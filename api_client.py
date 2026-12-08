import os
import requests
from dotenv import load_dotenv

load_dotenv()

class CourierAPIClient:
    def __init__(self, base_url: str = None, auth_token: str = None):
        self.base_url = base_url or os.getenv("API_BASE_URL", "http://127.0.0.1:5001/api")
        self.auth_token = auth_token or os.getenv("AUTH_TOKEN", "test_token_123")

        if not self.auth_token:
            raise ValueError("AUTH_TOKEN не задан")

    def _get_auth_header(self):
        """Возвращает заголовок авторизации."""
        return {"Authorization": f"Bearer {self.auth_token}"}

    def get_courier_by_id(self, courier_id: int):
        """Получает данные курьера по ID."""
        url = f"{self.base_url}/couriers/{courier_id}"
        headers = self._get_auth_header()
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()

    def create_courier(self, data: dict):
        """Создаёт нового курьера."""
        url = f"{self.base_url}/couriers"
        headers = self._get_auth_header()
        headers["Content-Type"] = "application/json"
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        return response.json()

    def delete_courier(self, courier_id: int):
        """Удаляет курьера по ID."""
        url = f"{self.base_url}/couriers/{courier_id}"
        headers = self._get_auth_header()
        response = requests.delete(url, headers=headers)
        response.raise_for_status()
        return response.json()