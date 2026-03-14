from fastapi import FastAPI
from src.api.router import router


app = FastAPI(title='lab3')

app.include_router(router=router)

