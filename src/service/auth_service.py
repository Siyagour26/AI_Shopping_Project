from sqlalchemy.ext.asyncio import AsyncSession

from src.model.admin import Admin
from src.repo.user_repo import UserRepo
from src.schema.user_schema import AdminCreate
from src.schema.auth_schema import LoginRequest
from src.utils.password import hash_password, verify_password
from src.utils.jwt import create_access_token


class AuthService:

    def __init__(self, session: AsyncSession):
        self.session = session
        self.user_repo = UserRepo(session)

    async def register(self, data: AdminCreate):

        existing_user = await self.user_repo.get_by_email(data.email)

        if existing_user:
            raise Exception("Email already exists")

        admin = Admin(
            email=data.email,
            password=hash_password(data.password)
        )

        await self.user_repo.create_user(admin)

        await self.session.commit()

        return {
            "message": "Registration Successful"
        }

    async def login(self, data: LoginRequest):

        user = await self.user_repo.get_by_email(data.email)

        if not user or not verify_password(data.password, user.password):
            raise Exception("Invalid email or password")

        token = create_access_token(
            {
                "user_id": user.id,
                "email": user.email
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }