from src.exception.resource_not_found import ResourceNotFound
from src.model import Admin
from src.repo.user_repo import UserRepo
from src.utils.password import verify_password


class AdminService:

    def __init__(self, session):
        self.admin_repo = UserRepo(session)

    async def save(self, admin):
        return await self.admin_repo.create_user(admin)

    async def authenticate(self, admin: Admin):
        db_admin = await self.admin_repo.get_by_email(admin.email)

        if not db_admin:
            raise ResourceNotFound("Invalid email id | Not found")

        return verify_password(admin.password, db_admin.password)

    async def get_admin_by_email(self, email: str):
        admin = await self.admin_repo.get_by_id(email)

        if not admin:
            raise ResourceNotFound("Admin not found")

        return admin