import pytest
import allure
from helpers.api_client import ApiClient
from helpers.data_generator import DataGenerator

@allure.feature("Создание пользователя")
class TestCreateUser:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.api_client = ApiClient()
        self.data_generator = DataGenerator()

    @allure.title("Создать уникального пользователя")
    def test_create_unique_user_success(self):
        email = self.data_generator.generate_email()
        password = self.data_generator.generate_password()
        name = self.data_generator.generate_name()
        
        response = self.api_client.create_user(email, password, name)
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert response_data["user"]["email"] == email
        assert response_data["user"]["name"] == name

    @allure.title("Создать пользователя, который уже зарегистрирован")
    def test_create_existing_user_fails(self, registered_user):
        response = self.api_client.create_user(
            registered_user["email"],
            registered_user["password"], 
            registered_user["name"]
        )
        
        assert response.status_code == 403
        response_data = response.json()
        assert response_data["success"] == False
        assert "User already exists" in response_data["message"]

    @allure.title("Создать пользователя без обязательного поля")
    def test_create_user_missing_field_fails(self):
        email = self.data_generator.generate_email()
        password = self.data_generator.generate_password()
        
        response = self.api_client.create_user(email, password, "")
        
        assert response.status_code == 403
        response_data = response.json()
        assert response_data["success"] == False