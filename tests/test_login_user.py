import allure
from data.messages import LOGIN_FAILED
from helpers.helper import generate_user
from methods.user_methods import UserMethods

@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Логин существующего пользователя")
    def test_login_existing_user(self, create_user):
        user, _ = create_user
        login_data = {
        "email": user["email"],
        "password": user["password"]
        }
        response = UserMethods.login_user(login_data)
        response_data = response.json()
        assert response.status_code == 200
        assert response_data["success"] is True
        assert "accessToken" in response_data

    @allure.title("Логин с неверным логином и паролем")
    def test_login_invalid_credentials(self):
        user = generate_user()
        login_data = {
            "email": user["email"],
            "password": user["password"]
        }
        response = UserMethods.login_user(login_data)
        response_data = response.json()
        assert response.status_code == 401
        assert response_data["success"] is False
        assert response_data["message"] == LOGIN_FAILED
