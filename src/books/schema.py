from pydantic import BaseModel, Field as PydanticField
from typing import Optional
from datetime import date
import uuid
from datetime import datetime
from decimal import Decimal

class Book(BaseModel):
    uid: uuid.UUID
    title: str
    author: str
    price: Decimal
    language: str
    publisher: str
    publish_date: Optional[datetime] = None
    page_count: int
    created_at : datetime
    updated_at : datetime


class BookCreation(BaseModel):
    title: str = PydanticField(max_length=200)
    author: str = PydanticField(max_length=100)
    price: Decimal = PydanticField(ge=0, max_digits=10, decimal_places=2)
    publish_date: Optional[datetime] = None
    language: str = PydanticField(max_length=50)
    publisher: str = PydanticField(max_length=100)
    page_count: int = PydanticField(gt=0) 

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Clean Code",
                "author": "Robert C. Martin",
                "price": 42.99,
                "publish_date": "2008-08-01T00:00:00",
                "language": "English",
                "publisher": "Prentice Hall",
                "page_count": 464
            }
        }



class BookUpdate(BaseModel):
    title: str
    author: str
    price: Decimal
    page_count: int
    publisher: str
    publish_date: Optional[datetime] = None
    language: str



class BookPatch(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[Decimal] = None
    page_count: Optional[int] = None
    publisher: Optional[str] = None
    published_date: Optional[str] = None
    language: Optional[str] = None
