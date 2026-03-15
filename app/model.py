from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
from app.config import MODEL_NAME
import asyncio

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME
).to(device)


model.eval()


def generate(prompt: str):

    inputs = tokenizer(prompt, return_tensors="pt").to(device)

    with torch.no_grad():

        outputs = model.generate(
            **inputs,
        )

    text = tokenizer.decode(outputs[0], skip_special_tokens=True)

    return text


async def generate_async(prompt: str):

    loop = asyncio.get_event_loop()

    result = await loop.run_in_executor(
        None,
        generate,
        prompt
    )

    return result