from fastapi import APIRouter, HTTPException

from app.http.client import HttpClient
from app.services.scraper_manager import ScraperManager
from app.scrapers.demostore.scraper import DemoStoreScraper


router = APIRouter()


http_client = HttpClient()

scrapers = [
    DemoStoreScraper(http_client)
]

manager = ScraperManager(scrapers)


@router.get("/search")
async def search(q: str):
    try:
        results = await manager.search(q)

        return {
            "query": q,
            "results": [p.dict() for p in results]
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )