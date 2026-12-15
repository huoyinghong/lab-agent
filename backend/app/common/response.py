from types import ClassMethodDescriptorType
from typing import Any
from pydantic import BaseModel


class Response(BaseModel):
    code: int
    message: str
    data: Any = None

    @classmethod
    def success(cls, code = 200, message = "Request succeeded", data = None):
        return cls(code=code, message = message, data = data)

    @classmethod
    def error(cls, code = 400, message = "Request failed"):
        return cls(code = code, message = message)