# src/service/flipkart_service.py

class FlipkartService:

    async def search(self, query: str):

        return [
            {
                "website": "Flipkart",
                "name": query,
                "price": 74999,
                "rating": 4.4,
                "link": "https://www.flipkart.com",
                "image": "https://via.placeholder.com/150"
            }
        ]