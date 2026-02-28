from pydantic import BaseModel, Field as pydanticField


from sqlmodel import SQLModel, Field, Column
import sqlalchemy.dialects.postgresql as pg
import uuid
from datetime import datetime


class userCreationModel(BaseModel):
    first_name: str = pydanticField(max_length=20)
    last_name: str = pydanticField(max_length=20)
    username: str = pydanticField(max_length=20)
    email: str = pydanticField(max_length=50)
    password: str = pydanticField(min_length=6)


class UserData(BaseModel):
    uid: uuid.UUID = Field(sa_column=Column(
        pg.UUID, nullable=False, primary_key=True,  default=uuid.uuid4))
    first_name: str
    last_name: str
    username: str
    email : str
    password_hash: str = Field(exclude=True)
    isVerified: bool = Field(default=False)
    created_At: datetime = Field(sa_column=Column(
        pg.TIMESTAMP, default=datetime.now))
    updated_At: datetime = Field(sa_column=Column(
        pg.TIMESTAMP, default=datetime.now))