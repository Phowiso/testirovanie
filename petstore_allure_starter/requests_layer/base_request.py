import requests


class BaseRequest:
    BASE_URL = "https://petstore.swagger.io/v2"

    def send_request(self, method: str, endpoint: str, **kwargs):
        url = f"{self.BASE_URL}{endpoint}"
        response = requests.request(method=method, url=url, **kwargs)
        return response
