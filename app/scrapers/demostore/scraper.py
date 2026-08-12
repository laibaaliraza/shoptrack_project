from app.scrapers.base import BaseScraper
from app.scrapers.demostore.parser import parse_products
from urllib.parse import quote

class DemoStoreScraper(BaseScraper):
    name="demostore"
    def __init__(self, http_client):
        self.http_client= http_client
    async def search(self, query: str):
        url=self.build_search_url(query)
        response=await self.http_client.get(url,scraper_name=self.name)
        return parse_products(
            response.text,
            source=self.name,
        )
    def build_search_url(self,query:str)-> str:
        return f"https://www.daraz.pk/catalog/?q={quote(query)}"