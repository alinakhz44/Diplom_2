import allure
from data.messages import INGREDIENTS_REQUIRED
from methods.order_methods import OrderMethods

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа авторизованным пользователем")
    def test_create_order_authorized(self, create_user):
        _, headers = create_user
        ingredients = OrderMethods.get_ingredients().json()["data"]
        body = {
            "ingredients": [
                ingredients[0]["_id"],
                ingredients[1]["_id"]
            ]
        }
        response = OrderMethods.create_order(body, headers)
        response_data = response.json()
        assert response.status_code == 200
        assert response_data["success"] is True
        assert response_data["order"]["number"] > 0

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization(self):
        ingredients = OrderMethods.get_ingredients().json()["data"]
        body = {
            "ingredients": [
                ingredients[0]["_id"],
                ingredients[1]["_id"]
            ]
        }
        response = OrderMethods.create_order(body)
        response_data = response.json()
        assert response.status_code == 200
        assert response_data["success"] is True
        assert response_data["order"]["number"] > 0

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self):
        ingredients = OrderMethods.get_ingredients().json()["data"]
        body = {
            "ingredients": [
                ingredients[0]["_id"],
                ingredients[1]["_id"]
            ]
        }
        response = OrderMethods.create_order(body)
        response_data = response.json()
        assert response.status_code == 200
        assert response_data["success"] is True
        assert response_data["order"]["number"] > 0

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self):
        body = {
            "ingredients": []
        }
        response = OrderMethods.create_order(body)
        response_data = response.json()
        assert response.status_code == 400
        assert response_data["success"] is False
        assert response_data["message"] == INGREDIENTS_REQUIRED

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_invalid_ingredient(self):
        body = {
            "ingredients": [
                "123456789"
            ]
        }
        response = OrderMethods.create_order(body)
        assert response.status_code == 500
