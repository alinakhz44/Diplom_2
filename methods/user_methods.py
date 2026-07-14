import requests
import allure
from data.urls import REGISTER_URL, LOGIN_URL, USER_URL

class UserMethods:
    @staticmethod
    @allure.step("Создать пользователя")
    def create_user(body):
        return requests.post(REGISTER_URL, json=body)

    @staticmethod
    @allure.step("Авторизовать пользователя")
    def login_user(body):
        return requests.post(LOGIN_URL, json=body)

    @staticmethod
    @allure.step("Изменить данные пользователя")
    def update_user(body, headers=None):
        return requests.patch(USER_URL, json=body, headers=headers)

    @staticmethod
    @allure.step("Удалить пользователя")
    def delete_user(headers):
        return requests.delete(USER_URL, headers=headers)
    