from datetime import datetime
from pydantic import BaseModel


class OrderResponseModel(BaseModel):
    id: int
    petId: int
    quantity: int
    shipDate: datetime | None = None
    status: str
    complete: bool


class ApiMessageModel(BaseModel):
    code: int
    type: str
    message: str
