from fastapi import FastAPI
from app.apis import router

app = FastAPI(
    title = 'Async AI Inference Server'
)

app.include_router(router)