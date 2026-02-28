from .models import User
from .schema import userCreationModel
from .utlis import generate_passwd_hash
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select


class UserService:
    async def get_user_by_email(self, email: str, session: AsyncSession):
        statement = select(User).where(email == User.email)

        result = await session.exec(statement)

        user = result.first()

        return user

    async def user_exists(self, email, session: AsyncSession):
        user = await self.get_user_by_email(email,session)
        return True if user is not None else False

    async def Create_User(self, user_Data: userCreationModel, session: AsyncSession):
        user_Data_dict = user_Data.model_dump()

        new_user = User(
            **user_Data_dict
        )
        new_user.password_hash = generate_passwd_hash(
            user_Data_dict['password'])

        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)

        return new_user