import pytest
import allure
from helpers.api_client import ApiClient
from helpers.data_generator import DataGenerator

@allure.feature("Изменение данных пользователя")
class TestUpdateUser:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.api_client = ApiClient()
        self.data_generator = DataGenerator()

    @allure.title("Изменение данных с авторизацией")
    def test_update_user_with_auth(self, auth_token):
        new_email = self.data_generator.generate_email()
        new_name = self.data_generator.generate_name()
        
        response = self.api_client.update_user(auth_token, email=new_email, name=new_name)
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert response_data["user"]["email"] == new_email
        assert response_data["user"]["name"] == new_name

    @allure.title("Изменение данных без авторизации")
    def test_update_user_without_auth_fails(self):
        new_email = self.data_generator.generate_email()
        
        response = self.api_client.update_user("", email=new_email)
        
        assert response.status_code == 401
        response_data = response.json()
        assert response_data["success"] == False