import allure
from models.store_models import OrderResponseModel, ApiMessageModel


@allure.feature("Store")
@allure.story("POST order")
@allure.title("Создание заказа")
def test_create_order(store_api):
    body = {
        "id": 5001,
        "petId": 10,
        "quantity": 2,
        "shipDate": "2026-03-30T10:00:00.000Z",
        "status": "placed",
        "complete": True
    }

    with allure.step("Отправить POST-запрос на создание заказа"):
        response = store_api.create_order(body)

    with allure.step("Проверить статус-код"):
        assert response.status_code == 200

    with allure.step("Провалидировать JSON заказа"):
        order = OrderResponseModel.model_validate(response.json())
        assert order.id == 5001


@allure.feature("Store")
@allure.story("GET order")
@allure.title("Получение заказа по id")
def test_get_order(store_api):
    with allure.step("Отправить GET-запрос"):
        response = store_api.get_order(5001)

    with allure.step("Проверить статус-код"):
        assert response.status_code == 200

    with allure.step("Провалидировать JSON заказа"):
        order = OrderResponseModel.model_validate(response.json())
        assert order.id == 5001


@allure.feature("Store")
@allure.story("DELETE order")
@allure.title("Удаление заказа")
def test_delete_order(store_api):
    with allure.step("Отправить DELETE-запрос"):
        response = store_api.delete_order(5001)

    with allure.step("Проверить статус-код"):
        assert response.status_code == 200

    with allure.step("Провалидировать сервисный ответ"):
        result = ApiMessageModel.model_validate(response.json())
        assert result.code == 200


@allure.feature("Store")
@allure.story("GET inventory")
@allure.title("Получение inventory")
def test_get_inventory(store_api):
    with allure.step("Отправить GET-запрос"):
        response = store_api.get_inventory()

    with allure.step("Проверить статус-код"):
        assert response.status_code == 200

    with allure.step("Проверить, что ответ является JSON-словарём"):
        assert isinstance(response.json(), dict)
