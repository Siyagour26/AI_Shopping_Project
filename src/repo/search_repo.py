from sqlalchemy import select
from src.model.search_history import SearchHistory

class SearchRepo:
    def __init__(self, session):
        self.session = session

    async def save_search(self, search: SearchHistory):
        self.session.add(search)
        await self.session.flush()
        return search

    async def get_history(self, user_id: int):
        stmt = (select(SearchHistory).where(SearchHistory.user_id == user_id).order_by(SearchHistory.created_at.desc()))
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def get_search_history(self, user_id: int):
        result = await self.session.execute(select(SearchHistory).where(SearchHistory.user_id == user_id).order_by(SearchHistory.created_at.desc()))
        return result.scalars().all()