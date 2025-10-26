from app.schemas.user import UserCreate
from app.models.user import User
from app.utils.hashing import hash_password
from app.repositories.user_repository import UserRepository

class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def create_user(self, user_in: UserCreate):
        existing = await self.user_repo.get_by_email(user_in.email)
        if existing:
            raise ValueError("User already exists")

        user = User(
            email=user_in.email,
            name=user_in.name,
            hashed_password=hash_password(user_in.password)
        )
        return await self.user_repo.create(user)

    async def get_users(self):
        return await self.user_repo.get_all()
