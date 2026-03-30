Как запускать:
1. py -m pip install -r requirements.txt
2. py -m pytest -s -v --alluredir=allure-results
3. allure generate -c --single-file allure-results -o allure-report
4. allure serve allure-results

Что есть в проекте:
- requests_layer/base_request.py — базовый класс
- requests_layer/user_requests.py — 4 запроса для user
- requests_layer/store_requests.py — 4 запроса для store
- models/*.py — модели Pydantic
- tests/*.py — тесты pytest + Allure
