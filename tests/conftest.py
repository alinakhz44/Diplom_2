import pytest
from helpers.helper import generate_user
from methods.user_methods import UserMethods

@pytest.fixture
def create_user():
    user = generate_user()
    response = UserMethods.create_user(user)
    access_token = response.json()["accessToken"]
    headers = {"Authorization": access_token}
    yield user, headers
    UserMethods.delete_user(headers)