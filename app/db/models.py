from sqlmodel import SQLModel, Field
from decimal import Decimal
from datetime import datetime


class TrackedProduct(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    url: str
    user_email: str
    desired_price: Decimal | None = None
    last_price: Decimal | None = None
    last_checked: datetime | None = None
    source: str


class PriceHistory(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    tracked_product_id: int = Field(
        foreign_key="trackedproduct.id"
    )
    price: Decimal
    currency: str
    timestamp: datetime = Field(
        default_factory=datetime.utcnow
    )