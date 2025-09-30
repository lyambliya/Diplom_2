import requests
from urls.api_urls import ApiUrls

class ApiClient:
    def __init__(self):
        self.base_url = ApiUrls.BASE_URL

    def create_user(self, email, password, name):
        payload = {"email": email, "password": password, "name": name}
        return requests.post(ApiUrls.CREATE_USER, json=payload)

    def login(self, email, password):
        payload = {"email": email, "password": password}
        return requests.post(ApiUrls.LOGIN, json=payload)

    def update_user(self, token, email=None, name=None, password=None):
        headers = {"Authorization": token} if token else {}
        payload = {}
        if email: payload["email"] = email
        if name: payload["name"] = name
        if password: payload["password"] = password
        return requests.patch(ApiUrls.USER_INFO, json=payload, headers=headers)

    def create_order(self, token, ingredients):
        headers = {"Authorization": token} if token else {}
        payload = {"ingredients": ingredients}
        return requests.post(ApiUrls.CREATE_ORDER, json=payload, headers=headers)

    def get_user_orders(self, token):
        headers = {"Authorization": token} if token else {}
        return requests.get(ApiUrls.GET_USER_ORDERS, headers=headers)

    def get_ingredients(self):
        return requests.get(ApiUrls.GET_INGREDIENTS)