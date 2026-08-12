from decimal import Decimal
from pydantic import BaseModel, HttpUrl

class Product(BaseModel):
    name: str
    price: Decimal
    currency: str
    url: HttpUrl
    source: str
    availability: str | None=None
