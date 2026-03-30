import allure
from models.user_models import UserResponseModel, ApiMessageModel


@allure.feature("User")
@allure.story("POST user")
@allure.title("Создание пользователя")
def test_create_user(user_api):
    body = {
        "id": 1001,
        "username": "exam_user_1001",
        "firstName": "Ivan",
        "lastName": "Ivanov",
        "email": "ivanov@test.ru",
        "password": "12345",
        "phone": "79990000000",
        "userStatus": 1
    }

    with allure.step("Отправить POST-запрос на создание пользователя"):
        response = user_api.create_user(body)

    with allure.step("Проверить статус-код"):
        assert response.status_code == 200

    with allure.step("Провалидировать сервисный ответ"):
        result = ApiMessageModel.model_validate(response.json())
        assert result.message == "1001"


@allure.feature("User")
@allure.story("GET user")
@allure.title("Получение пользователя по username")
def test_get_user(user_api):
    with allure.step("Отправить GET-запрос"):
        response = user_api.get_user("exam_user_1001")

    with allure.step("Проверить статус-код"):
        assert response.status_code == 200

    with allure.step("Провалидировать JSON пользователя"):
        user = UserResponseModel.model_validate(response.json())
        assert user.username == "exam_user_1001"


@allure.feature("User")
@allure.story("PUT user")
@allure.title("Обновление пользователя")
def test_update_user(user_api):
    body = {
        "id": 1001,
        "username": "exam_user_1001",
        "firstName": "Petr",
        "lastName": "Petrov",
        "email": "petrov@test.ru",
        "password": "12345",
        "phone": "79991111111",
        "userStatus": 1
    }

    with allure.step("Отправить PUT-запрос"):
        response = user_api.update_user("exam_user_1001", body)

    with allure.step("Проверить статус-код"):
        assert response.status_code == 200

    with allure.step("Провалидировать сервисный ответ"):
        result = ApiMessageModel.model_validate(response.json())
        assert result.code == 200


@allure.feature("User")
@allure.story("DELETE user")
@allure.title("Удаление пользователя")
def test_delete_user(user_api):
    with allure.step("Отправить DELETE-запрос"):
        response = user_api.delete_user("exam_user_1001")

    with allure.step("Проверить статус-код"):
        assert response.status_code == 200

    with allure.step("Провалидировать сервисный ответ"):
        result = ApiMessageModel.model_validate(response.json())
        assert result.code == 200
