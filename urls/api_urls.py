class ApiUrls:
    BASE_URL = "https://stellarburgers.nomoreparties.site/api"
    CREATE_USER = f"{BASE_URL}/auth/register"
    LOGIN = f"{BASE_URL}/auth/login"
    USER_INFO = f"{BASE_URL}/auth/user"
    CREATE_ORDER = f"{BASE_URL}/orders"
    GET_USER_ORDERS = f"{BASE_URL}/orders"
    GET_INGREDIENTS = f"{BASE_URL}/ingredients"