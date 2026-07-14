import requests
import allure
from data.urls import ORDERS_URL, INGREDIENTS_URL

class OrderMethods:
    @staticmethod
    @allure.step("Получить ингредиенты")
    def get_ingredients():
        return requests.get(INGREDIENTS_URL)

    @staticmethod
    @allure.step("Создать заказ")
    def create_order(body, headers=None):
        return requests.post(
            ORDERS_URL,
            json=body,
            headers=headers
        )

    @staticmethod
    @allure.step("Получить заказы пользователя")
    def get_user_orders(headers=None):
        return requests.get(
            ORDERS_URL,
            headers=headers
        )
    