from requests_layer.base_request import BaseRequest


class StoreApi(BaseRequest):

    def create_order(self, body: dict):
        return self.send_request("POST", "/store/order", json=body)

    def get_order(self, order_id: int):
        return self.send_request("GET", f"/store/order/{order_id}")

    def delete_order(self, order_id: int):
        return self.send_request("DELETE", f"/store/order/{order_id}")

    def get_inventory(self):
        return self.send_request("GET", "/store/inventory")
