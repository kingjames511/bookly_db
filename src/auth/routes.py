from fastapi import APIRouter, Depends
from .service import UserService
from src.book_db.main import get_session
from .schema import userCreationModel, UserData
from fastapi import HTTPException, status

auth_Router = APIRouter()
auth_service = UserService()

@auth_Router.post('/sign-up', response_model=UserData, status_code=status.HTTP_201_CREATED)
async def create_user(user_data: userCreationModel, session=Depends(get_session)):
    email = user_data.email
    user_exists = await auth_service.user_exists(email, session)

    if user_exists:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='User with this email already exists')
    
    new_user = await auth_service.Create_User(user_data, session)
    return new_user
    
