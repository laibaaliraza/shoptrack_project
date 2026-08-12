from decimal import Decimal
class NotificationService:
    async def send_price_drop(self, user_email: str, product_name: str, old_price: Decimal, new_price: Decimal):
        print(f"Price drop: {product_name} {old_price} -> {new_price}. Notifying {user_email}")
