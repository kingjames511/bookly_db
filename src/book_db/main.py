from sqlmodel import SQLModel
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession
from src.config import Config

# Create async engine
engine = create_async_engine(
    url=Config.DATABASE_URL, 
    echo=True
)

async def init_db():
    async with engine.begin() as conn:
        from src.books.models import Book
        await conn.run_sync(SQLModel.metadata.create_all)
        print("Database initialized successfully.")

async def get_session() -> AsyncSession:
   
    Session = async_sessionmaker(
        bind=engine, 
        class_=AsyncSession, 
        expire_on_commit=False
    )
    async with Session() as session:
        yield session