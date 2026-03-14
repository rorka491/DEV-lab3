from pydantic import BaseModel, Field


class BaseResponse(BaseModel):
    number: int
    operation: str

class NumberModel(BaseModel):
    json_param: int = Field(..., alias='jsonParam', ge=1, le=10)


