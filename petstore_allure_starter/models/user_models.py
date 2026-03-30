from pydantic import BaseModel


class UserResponseModel(BaseModel):
    id: int | None = None
    username: str
    firstName: str | None = None
    lastName: str | None = None
    email: str | None = None
    password: str | None = None
    phone: str | None = None
    userStatus: int | None = None


class ApiMessageModel(BaseModel):
    code: int
    type: str
    message: str
