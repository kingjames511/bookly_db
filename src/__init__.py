from fastapi import FastAPI
from src.books.route import book_router
from src.auth.routes import auth_Router
from contextlib import asynccontextmanager
from src.book_db.main import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code
    print("Starting up...")
    await init_db()
    yield
    # Shutdown code
    print("Shutting down...")
version = 'v1'
app = FastAPI(
    title="booky",
    version=version,
    description='A REST API for book review web service  ', lifespan = lifespan

)


app.include_router( book_router, prefix=f'/api/{version}/books', tags=['books'])
app.include_router(auth_Router, prefix=f'/api/{version}/auth', tags=['auth'])
