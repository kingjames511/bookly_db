from sqlmodel import SQLModel, Field, Column
import sqlalchemy.dialects.postgresql as pg
from sqlalchemy import text
from datetime import datetime
from decimal import Decimal
import uuid
from typing import Optional


class Book(SQLModel, table=True):
    __tablename__ = 'books'
 
    uid: uuid.UUID = Field(
        sa_column=Column(
            pg.UUID,
            nullable=False,
            primary_key=True,
            default=uuid.uuid4 
        )
    )
 
    title: str = Field(max_length=200)
    author: str = Field(max_length=100)
    language: str = Field(max_length=50)
    publisher: str = Field(max_length=100)
    
    # Numeric fields
    price: Decimal = Field(max_digits=10, decimal_places=2)
    page_count: int = Field(gt=0)  # Must be positive
    
 
    publish_date: Optional[datetime] = None
    
    # Timestamps - Auto-managed by database
    created_at: datetime = Field(
        sa_column=Column(
            pg.TIMESTAMP,
            server_default=text('CURRENT_TIMESTAMP'),
            nullable=False
        )
    )
    
    updated_at: datetime = Field(
        sa_column=Column(
            pg.TIMESTAMP,
            server_default=text('CURRENT_TIMESTAMP'),
            onupdate=text('CURRENT_TIMESTAMP'),
            nullable=False
        )
    )

    def __repr__(self) -> str:
        return f"<Book(title='{self.title}', author='{self.author}')>"