import asyncio

async def exponential_backoff(attempt: int, base_delay: float):
    delay = base_delay * (2 ** attempt)
    await asyncio.sleep(delay)