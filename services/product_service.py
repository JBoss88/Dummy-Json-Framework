from client.http_client import HttpClient
from models.product import Product


class ProductService:
    def __init__(self, client: HttpClient) -> None:
        self.client = client

    def add_product(self, title: str) -> tuple[int, Product]:
        res = self.client.post("/products/add", json={"title": title})
        return res.status_code, Product(**res.json())
