from requests_layer.base_request import BaseRequest


class UserApi(BaseRequest):

    def create_user(self, body: dict):
        return self.send_request("POST", "/user", json=body)

    def get_user(self, username: str):
        return self.send_request("GET", f"/user/{username}")

    def update_user(self, username: str, body: dict):
        return self.send_request("PUT", f"/user/{username}", json=body)

    def delete_user(self, username: str):
        return self.send_request("DELETE", f"/user/{username}")
