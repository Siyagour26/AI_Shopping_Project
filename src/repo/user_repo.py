from sqlalchemy import select

from src.model.admin import Admin


class UserRepo:

    def __init__(self, session):
        self.session = session

    async def create_user(self, user: Admin):
        self.session.add(user)
        await self.session.flush()
        return user

    async def get_by_email(self, email: str):
        stmt = select(Admin).where(Admin.email == email)

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def get_by_id(self, user_id: int):
        stmt = select(Admin).where(Admin.id == user_id)

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()