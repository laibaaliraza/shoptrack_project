from apscheduler.schedulers.asyncio import AsyncIOScheduler

from app.db import get_session
from app.db.models import TrackedProduct


scheduler = AsyncIOScheduler()


async def check_prices():
    print("Starting scheduled price check...")

    session = get_session()

    try:
        products = session.query(TrackedProduct).all()

        print(f"Found {len(products)} tracked products")

        for product in products:
            print(f"Checking product: {product.url}")

    except Exception as e:
        session.rollback()
        print(f"Price check failed: {e}")

    finally:
        session.close()

    print("Scheduled price check completed.")


scheduler.add_job(
    check_prices,
    "interval",
    minutes=1,
)