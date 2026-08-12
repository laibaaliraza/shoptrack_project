from decimal import Decimal
from bs4 import BeautifulSoup
from app.models.product import Product

def parse_products(html: str, source: str)-> list[Product]:
    soup=BeautifulSoup(html,"html.parser")
    products=[]
    for item in soup.select(".product"):
        name_element=item.select_one(".product-name")
        price_element=item.select_one(".price")
        link_element=item.select_one("a")
        if not name_element or not price_element or not link_element:
            continue
        price_text=price_element.get_text(strip=True)
        products.append(
            Product(
                name=name_element.get_text("strip=True"),
                price=Decimal(price_text.replace("$","")),
                currency="USD",
                url=link_element.get("href"),
                source=source
            )
        )
    return products