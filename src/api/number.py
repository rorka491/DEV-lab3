from random import randint
from fastapi import APIRouter, Query
from src.schemas import BaseResponse, NumberModel
from src.utils import get_random_operation

router = APIRouter(prefix='/number')


@router.get('')
async def get_number_get(
    param: int = Query(..., ge=1, le=10)
):
    number = randint(1, 100)
    result = number * param
    return BaseResponse(number=result, operation=get_random_operation())


@router.post('')
async def get_number_post(data: NumberModel):
    number = randint(1, 100)
    result = number * data.json_param
    return BaseResponse(number=result, operation=get_random_operation())


@router.delete('')
async def get_number_delete():
    result = randint(1, 100)
    return BaseResponse(number=result, operation=get_random_operation())

