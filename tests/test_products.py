from models.product import Product
from services.product_service import ProductService


class TestAddProduct:
    def test_status_is_200(self, product_service: ProductService) -> None:
        status_code, _ = product_service.add_product("BMW Pencil")
        assert status_code == 201

    def test_returns_product_model(self, product_service: ProductService) -> None:
        _, product = product_service.add_product("BMW Pencil")
        assert isinstance(product, Product)

    def test_product_has_id(self, product_service: ProductService) -> None:
        _, product = product_service.add_product("BMW Pencil")
        assert product.id > 0

    def test_title_matches(self, product_service: ProductService) -> None:
        _, product = product_service.add_product("BMW Pencil")
        assert product.title == "BMW Pencil"
