import asyncio

from src.service.shopping_service import ShoppingService


async def main():

    products = await ShoppingService().search("iPhone 16")

    for product in products:
        print(product)


asyncio.run(main())