from helpers.api_client import ApiClient
from helpers.data_generator import DataGenerator

class DataManager:
    def __init__(self):
        self.api_client = ApiClient()
        self.data_generator = DataGenerator()
    
    def create_test_user(self):
        email = self.data_generator.generate_email()
        password = self.data_generator.generate_password()
        name = self.data_generator.generate_name()
        
        response = self.api_client.create_user(email, password, name)
        if response.status_code != 200:
            raise Exception(f"Failed to create test user: {response.text}")
        
        return {"email": email, "password": password, "name": name}
    
    def get_auth_token(self, user_data):
        response = self.api_client.login(user_data["email"], user_data["password"])
        if response.status_code != 200:
            raise Exception(f"Failed to get auth token: {response.text}")
        return response.json()["accessToken"]
    
    def get_ingredients(self):
        response = self.api_client.get_ingredients()
        if response.status_code != 200:
            raise Exception(f"Failed to get ingredients: {response.text}")
        ingredients_data = response.json()["data"]
        return [ingredient["_id"] for ingredient in ingredients_data[:2]]