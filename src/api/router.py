from fastapi import APIRouter
from src.api.number import router as number_router

router = APIRouter(prefix='/api/v1')

router.include_router(router=number_router)