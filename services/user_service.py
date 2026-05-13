from client.http_client import HttpClient
from models.user import LoginResponse, User, UsersListResponse


class UserService:
    def __init__(self, client: HttpClient) -> None:
        self.client = client

    def get_user(self, user_id: int) -> tuple[int, User]:
        res = self.client.get(f"/users/{user_id}")
        return res.status_code, User(**res.json())

    def get_all_users(self) -> tuple[int, UsersListResponse]:
        res = self.client.get("/users")
        return res.status_code, UsersListResponse(**res.json())

    def login(self, username: str, password: str) -> tuple[int, LoginResponse]:
        res = self.client.post(
            "/auth/login",
            json={"username": username, "password": password},
        )
        return res.status_code, LoginResponse(**res.json())
