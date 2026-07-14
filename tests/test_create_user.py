import allure
from data.messages import USER_EXISTS, REQUIRED_FIELDS
from helpers.helper import generate_user
from methods.user_methods import UserMethods

@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        user = generate_user()
        response = UserMethods.create_user(user)
        response_data = response.json()
        assert response.status_code == 200
        assert response_data["success"] is True
        assert "accessToken" in response_data
        headers = {"Authorization": response_data["accessToken"]}
        UserMethods.delete_user(headers)

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, create_user):
        user, _ = create_user
        response = UserMethods.create_user(user)
        response_data = response.json()
        assert response.status_code == 403
        assert response_data["success"] is False
        assert response_data["message"] == USER_EXISTS

    @allure.title("Создание пользователя без обязательного поля")
    def test_create_user_without_required_field(self):
        user = generate_user()
        user.pop("email")
        response = UserMethods.create_user(user)
        response_data = response.json()
        assert response.status_code == 403
        assert response_data["success"] is False
        assert response_data["message"] == REQUIRED_FIELDS
