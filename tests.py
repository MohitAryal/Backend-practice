import asyncio
import httpx
import time

URL = "http://localhost:8000/generate"

payload = {"prompt": "Explain neural networks simply"}


async def send_request(client):

    start = time.time()

    r = await client.post(URL, json=payload)

    latency = time.time() - start

    return latency


async def run_test():

    tasks = []

    async with httpx.AsyncClient(timeout=300) as client:

        for _ in range(200):
            tasks.append(send_request(client))

        results = await asyncio.gather(*tasks)

    print("Average latency:", sum(results) / len(results))
    print("Max latency:", max(results))


asyncio.run(run_test())