from src.service.shopping_service import ShoppingService


class CompareService:

    async def compare(self, query: str):

        products = await ShoppingService().search(query)

        def get_price(product):
            price = str(product.get("price", ""))

            cleaned = "".join(c for c in price if c.isdigit() or c == ".")

            try:
                return float(cleaned)
            except ValueError:
                return float("inf")

        products.sort(key=get_price)

        return products