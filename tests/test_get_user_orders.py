import allure
from data.messages import UNAUTHORIZED
from methods.order_methods import OrderMethods

@allure.feature("Получение заказов пользователя")
class TestGetUserOrders:

    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_user_orders_authorized(self, create_user):
        _, headers = create_user
        response = OrderMethods.get_user_orders(headers)
        response_data = response.json()
        assert response.status_code == 200
        assert response_data["success"] is True
        assert "orders" in response_data
        assert isinstance(response_data["orders"], list)

    @allure.title("Получение заказов неавторизованного пользователя")
    def test_get_user_orders_without_authorization(self):
        response = OrderMethods.get_user_orders()
        response_data = response.json()
        assert response.status_code == 401
        assert response_data["success"] is False
        assert response_data["message"] == UNAUTHORIZED
