import pytest

@pytest.fixture
def data_manager():
    from helpers.data_manager import DataManager
    return DataManager()

@pytest.fixture
def registered_user(data_manager):
    return data_manager.create_test_user()

@pytest.fixture
def auth_token(data_manager, registered_user):
    return data_manager.get_auth_token(registered_user)

@pytest.fixture
def ingredients(data_manager):
    return data_manager.get_ingredients()