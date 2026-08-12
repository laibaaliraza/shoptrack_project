import httpx
import time
from app.core.metrics import (
    Scraper_Requests,
    Scraper_Active_requests,
    Scraper_Errors,
    Scraper_Duration,
)
from app.core.config import settings
from app.core.retry import exponential_backoff


class HttpClient:
    def __init__(self):
        self.timeout = httpx.Timeout(settings.scraper_timeout)

        self.client = httpx.AsyncClient(
            timeout=self.timeout,
            headers={
                "User-Agent": settings.user_agent,
            },
        )

    async def get(
        self,
        url: str,
        scraper_name: str = "unknown",
    ) -> httpx.Response:

        for attempt in range(settings.max_retries):
            Scraper_Requests.labels(
                scraper=scraper_name
            ).inc()

            Scraper_Active_requests.labels(
                scraper=scraper_name
            ).inc()

            start_time = time.perf_counter()

            try:
                response = await self.client.get(url)
                response.raise_for_status()

                return response

            except Exception:
                Scraper_Errors.labels(
                    scraper=scraper_name
                ).inc()

                if attempt == settings.max_retries - 1:
                    raise

                await exponential_backoff(
                    attempt,
                    settings.retry_base_delay,
                )

            finally:
                duration = time.perf_counter() - start_time

                Scraper_Duration.labels(
                    scraper=scraper_name
                ).observe(duration)

                Scraper_Active_requests.labels(
                    scraper=scraper_name
                ).dec()

    async def close(self):
        await self.client.aclose()