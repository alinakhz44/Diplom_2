import allure
from data.messages import UNAUTHORIZED
from methods.user_methods import UserMethods

@allure.feature("Изменение данных пользователя")
class TestUpdateUser:

    @allure.title("Изменение email авторизованного пользователя")
    def test_update_email_authorized(self, create_user):
        _, headers = create_user
        body = {"email": "new_email@mail.ru"}
        response = UserMethods.update_user(body, headers)
        response_data = response.json()
        assert response.status_code == 200
        assert response_data["success"] is True
        assert response_data["user"]["email"] == "new_email@mail.ru"

    @allure.title("Изменение password авторизованного пользователя")
    def test_update_password_authorized(self, create_user):
        _, headers = create_user
        body = {"password": "new_password"}
        response = UserMethods.update_user(body, headers)
        response_data = response.json()
        assert response.status_code == 200
        assert response_data["success"] is True

    @allure.title("Изменение name авторизованного пользователя")
    def test_update_name_authorized(self, create_user):
        _, headers = create_user
        body = {"name": "NewName"}
        response = UserMethods.update_user(body, headers)
        response_data = response.json()
        assert response.status_code == 200
        assert response_data["success"] is True
        assert response_data["user"]["name"] == "NewName"

    @allure.title("Изменение данных без авторизации")
    def test_update_user_without_authorization(self):
        body = {"name": "NewName"}
        response = UserMethods.update_user(body)
        response_data = response.json()
        assert response.status_code == 401
        assert response_data["success"] is False
        assert response_data["message"] == UNAUTHORIZED
