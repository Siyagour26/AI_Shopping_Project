# src/service/croma_service.py

class CromaService:

    async def search(self, query: str):

        return [
            {
                "website": "Croma",
                "name": query,
                "price": 77000,
                "rating": 4.7,
                "link": "https://www.croma.com",
                "image": "https://via.placeholder.com/150"
            }
        ]