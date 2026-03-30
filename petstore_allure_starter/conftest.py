import pytest
from requests_layer.user_requests import UserApi
from requests_layer.store_requests import StoreApi


@pytest.fixture()
def user_api():
    return UserApi()


@pytest.fixture()
def store_api():
    return StoreApi()
