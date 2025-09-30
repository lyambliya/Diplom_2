import pytest
import allure
from helpers.api_client import ApiClient

@allure.feature("Получение заказов конкретного пользователя")
class TestGetUserOrders:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.api_client = ApiClient()

    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_user_orders_with_auth(self, auth_token, ingredients):
        self.api_client.create_order(auth_token, ingredients)
        
        response = self.api_client.get_user_orders(auth_token)
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "orders" in response_data

    @allure.title("Получение заказов неавторизованного пользователя")
    def test_get_user_orders_without_auth_fails(self):
        response = self.api_client.get_user_orders("")
        
        assert response.status_code == 401
        response_data = response.json()
        assert response_data["success"] == False