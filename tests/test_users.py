import pytest
from config.settings import DEFAULT_PASSWORD, DEFAULT_USERNAME
from models.user import LoginResponse, User, UsersListResponse
from services.user_service import UserService


class TestGetUser:
    def test_status_is_200(self, user_service: UserService) -> None:
        status_code, _ = user_service.get_user(1)
        assert status_code == 200

    def test_returns_user_model(self, user_service: UserService) -> None:
        _, user = user_service.get_user(1)
        assert isinstance(user, User)

    def test_user_id_matches(self, user_service: UserService) -> None:
        _, user = user_service.get_user(1)
        assert user.id == 1

    def test_user_has_full_name(self, user_service: UserService) -> None:
        _, user = user_service.get_user(1)
        assert user.firstName
        assert user.lastName

    def test_user_has_nested_address(self, user_service: UserService) -> None:
        _, user = user_service.get_user(1)
        assert user.address.city
        assert user.address.coordinates.lat is not None

    def test_user_has_nested_company(self, user_service: UserService) -> None:
        _, user = user_service.get_user(1)
        assert user.company.name
        assert user.company.address.city

    def test_user_has_bank_info(self, user_service: UserService) -> None:
        _, user = user_service.get_user(1)
        assert user.bank.cardType
        assert user.bank.currency

    def test_user_has_crypto(self, user_service: UserService) -> None:
        _, user = user_service.get_user(1)
        assert user.crypto.coin
        assert user.crypto.wallet


class TestGetAllUsers:
    def test_status_is_200(self, user_service: UserService) -> None:
        status_code, _ = user_service.get_all_users()
        assert status_code == 200

    def test_returns_users_list_response(self, user_service: UserService) -> None:
        _, result = user_service.get_all_users()
        assert isinstance(result, UsersListResponse)

    def test_users_list_is_not_empty(self, user_service: UserService) -> None:
        _, result = user_service.get_all_users()
        assert len(result.users) > 0

    def test_total_is_positive(self, user_service: UserService) -> None:
        _, result = user_service.get_all_users()
        assert result.total > 0

    def test_each_user_has_id(self, user_service: UserService) -> None:
        _, result = user_service.get_all_users()
        assert all(user.id > 0 for user in result.users)


class TestLoginUser:
    def test_status_is_200(self, user_service: UserService) -> None:
        status_code, _ = user_service.login(DEFAULT_USERNAME, DEFAULT_PASSWORD)
        assert status_code == 200

    def test_returns_login_response(self, user_service: UserService) -> None:
        _, result = user_service.login(DEFAULT_USERNAME, DEFAULT_PASSWORD)
        assert isinstance(result, LoginResponse)

    def test_access_token_is_present(self, user_service: UserService) -> None:
        _, result = user_service.login(DEFAULT_USERNAME, DEFAULT_PASSWORD)
        assert result.accessToken

    def test_refresh_token_is_present(self, user_service: UserService) -> None:
        _, result = user_service.login(DEFAULT_USERNAME, DEFAULT_PASSWORD)
        assert result.refreshToken

    def test_username_matches(self, user_service: UserService) -> None:
        _, result = user_service.login(DEFAULT_USERNAME, DEFAULT_PASSWORD)
        assert result.username == DEFAULT_USERNAME
