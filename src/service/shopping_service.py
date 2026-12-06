from serpapi import GoogleSearch
from src.config.settings import SERP_API_KEY

class ShoppingService:

    async def search(self, query: str):

        params = {
            "engine": "google_shopping",
            "q": query,
            "api_key": SERP_API_KEY,
            "gl": "in",
            "hl": "en"
        }

        search = GoogleSearch(params)

        result = search.get_dict()

        products = []

        for item in result.get("shopping_results", []):

            products.append(
                {
                    "website": item.get("source", "Unknown"),
                    "name": item.get("title", ""),
                    "price": item.get("price", ""),
                    "rating": item.get("rating", ""),
                    "link": item.get("link", ""),
                    "image": item.get("thumbnail", "")
                }
            )

        return products