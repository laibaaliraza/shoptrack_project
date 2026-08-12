from abc import ABC, abstractmethod
from app.models.product import Product

class BaseScraper(ABC):
    name: str
    @abstractmethod
    async def search(self, query:str)-> list[Product]:
        "Searching for products(in app/scrapers/base.py)"
        raise NotImplementedError
    