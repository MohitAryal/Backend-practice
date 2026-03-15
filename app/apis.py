import asyncio
from fastapi import APIRouter
from app.concurrency import semaphore
from app.model import generate_async
from pydantic import BaseModel

class PromptRequest(BaseModel):
    prompt: str

router = APIRouter()


@router.post('/generate')
async def generate_response(req: PromptRequest):
    
    async with semaphore:
        
        response = await generate_async(req.prompt)
        
        return response