import pytest
from client.http_client import HttpClient
from services.product_service import ProductService
from services.user_service import UserService


@pytest.fixture(scope="session")
def http_client() -> HttpClient:
    return HttpClient()


@pytest.fixture(scope="session")
def user_service(http_client: HttpClient) -> UserService:
    return UserService(http_client)


@pytest.fixture(scope="session")
def product_service(http_client: HttpClient) -> ProductService:
    return ProductService(http_client)
