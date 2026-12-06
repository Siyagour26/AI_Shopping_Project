# src/service/amazon_service.py

class AmazonService:

    async def search(self, query: str):

        return [
            {
                "website": "Amazon",
                "name": query,
                "price": 76000,
                "rating": 4.5,
                "link": "https://www.amazon.in",
                "image": "https://via.placeholder.com/150"
            }
        ]