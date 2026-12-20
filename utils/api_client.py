"""Thin wrapper around `requests` for the restful-booker API."""
import requests

from utils import config


class BookerClient:
    def __init__(self, base_url: str = config.API_BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(
            {"Content-Type": "application/json", "Accept": "application/json"}
        )

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    def create_token(self, username=config.API_ADMIN_USER, password=config.API_ADMIN_PASSWORD):
        return self.session.post(
            self._url("/auth"),
            json={"username": username, "password": password},
            timeout=config.API_TIMEOUT,
        )

    def create_booking(self, payload: dict):
        return self.session.post(self._url("/booking"), json=payload, timeout=config.API_TIMEOUT)

    def get_booking(self, booking_id: int):
        return self.session.get(self._url(f"/booking/{booking_id}"), timeout=config.API_TIMEOUT)

    def update_booking(self, booking_id: int, payload: dict, token: str):
        return self.session.put(
            self._url(f"/booking/{booking_id}"),
            json=payload,
            headers={"Cookie": f"token={token}"},
            timeout=config.API_TIMEOUT,
        )

    def delete_booking(self, booking_id: int, token: str):
        return self.session.delete(
            self._url(f"/booking/{booking_id}"),
            headers={"Cookie": f"token={token}"},
            timeout=config.API_TIMEOUT,
        )
