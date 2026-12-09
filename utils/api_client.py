"""Cliente HTTP simple para JSONPlaceholder que registra cada petición en el log."""
import requests

from utils.logger import get_logger

BASE_URL = "https://jsonplaceholder.typicode.com"
log = get_logger("api")


class ApiClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()

    def request(self, method, path, **kwargs):
        url = f"{self.base_url}{path}"
        log.info("%s %s", method, url)
        response = self.session.request(method, url, timeout=15, **kwargs)
        log.info("-> %s", response.status_code)
        return response

    def get(self, path, **kwargs):
        return self.request("GET", path, **kwargs)

    def post(self, path, **kwargs):
        return self.request("POST", path, **kwargs)

    def delete(self, path, **kwargs):
        return self.request("DELETE", path, **kwargs)
