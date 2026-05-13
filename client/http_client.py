import requests
from config.settings import BASE_URL


class HttpClient:
    def __init__(self, base_url: str = BASE_URL) -> None:
        self.base_url = base_url.rstrip("/")
        self.s = requests.Session()

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.s.get(f"{self.base_url}/{path.lstrip('/')}", **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self.s.post(f"{self.base_url}/{path.lstrip('/')}", **kwargs)
