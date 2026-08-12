import asyncio
import logging
logger = logging.getLogger(__name__)

class ScraperManager:
    def __init__(self, scrapers):
        self.scrapers = scrapers
    async def search(self, query):
        tasks = [
            scraper.search(query)
            for scraper in self.scrapers
        ]
        results = await asyncio.gather(
            *tasks,
            return_exceptions=True
        )

        all_products = []
        for scraper, result in zip(self.scrapers, results):
            if isinstance(result, Exception):
                logger.error(
                    "Scraper %s failed: %s",
                    scraper.__class__.__name__,
                    result,
                )
                continue
            if isinstance(result, list):
                all_products.extend(result)
        return all_products