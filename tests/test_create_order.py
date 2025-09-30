import pytest
import allure
from helpers.api_client import ApiClient

@allure.feature("Создание заказа")
class TestCreateOrder:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.api_client = ApiClient()

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients(self, auth_token, ingredients):
        response = self.api_client.create_order(auth_token, ingredients)
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "order" in response_data

    @allure.title("Создание заказа без авторизации с ингредиентами")
    def test_create_order_without_auth_with_ingredients(self, ingredients):
        response = self.api_client.create_order("", ingredients)
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True

    @allure.title("Создание заказа с авторизацией без ингредиентов")
    def test_create_order_with_auth_without_ingredients(self, auth_token):
        response = self.api_client.create_order(auth_token, [])
        
        assert response.status_code == 400
        response_data = response.json()
        assert response_data["success"] == False
        assert "Ingredient ids must be provided" in response_data["message"]

    @allure.title("Создание заказа без авторизации и без ингредиентов")
    def test_create_order_without_auth_without_ingredients(self):
        response = self.api_client.create_order("", [])
        
        assert response.status_code == 400
        response_data = response.json()
        assert response_data["success"] == False

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_ingredient_hash(self, auth_token):
        invalid_ingredients = ["invalid_hash_1", "invalid_hash_2"]
        response = self.api_client.create_order(auth_token, invalid_ingredients)
        
        assert response.status_code == 500