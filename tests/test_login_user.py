import pytest
import allure
from helpers.api_client import ApiClient

@allure.feature("Логин пользователя")
class TestLoginUser:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.api_client = ApiClient()

    @allure.title("Логин под существующим пользователем")
    def test_login_existing_user_success(self, registered_user):
        response = self.api_client.login(
            registered_user["email"], 
            registered_user["password"]
        )
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "accessToken" in response_data

    @allure.title("Логин с неверным логином и паролем")
    def test_login_with_invalid_credentials_fails(self):
        response = self.api_client.login("invalid@email.com", "wrongpassword")
        
        assert response.status_code == 401
        response_data = response.json()
        assert response_data["success"] == False