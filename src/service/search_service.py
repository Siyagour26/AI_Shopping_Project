from src.model.search_history import SearchHistory
from src.repo.search_repo import SearchRepo
from src.service.compare_service import CompareService


class SearchService:

    def __init__(self, session):
        self.search_repo = SearchRepo(session)

    async def search_product(self, user_id: int, query: str):

        history = SearchHistory(
            user_id=user_id,
            query=query
        )

        await self.search_repo.save_search(history)

        products = await CompareService().compare(query)

        return products

    async def history(self, user_id: int):
        return await self.search_repo.get_search_history(user_id)