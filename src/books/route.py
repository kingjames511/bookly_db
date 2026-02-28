from fastapi.exceptions import HTTPException
from typing import List
from src.books.schema import Book, BookCreation, BookUpdate
from fastapi import APIRouter, status, Depends
from src.book_db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession
from src.books.service import BookService

book_router = APIRouter()
book_service = BookService()


@book_router.get('', response_model=List[Book])
async def get_books(session: AsyncSession = Depends(get_session)) -> List[Book]:
    try:
        books = await book_service.get_all_books(session)
        return books if books else []
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch books: {str(e)}"
        )


@book_router.get('/{book_uid}', response_model=Book)
async def get_by_id(
    book_uid: str, 
    session: AsyncSession = Depends(get_session)
) -> Book:
    try:
        book = await book_service.get_book_by_uid(session, book_uid)
        
        if book is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Book with uid {book_uid} not found'
            )
        
        return book
        
    except HTTPException:
        raise  
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch book: {str(e)}"
        )


@book_router.post('/', response_model=Book, status_code=status.HTTP_201_CREATED)
async def create_book(
    book: BookCreation, 
    session: AsyncSession = Depends(get_session)
) -> Book:
    try:
        new_book = await book_service.create_book(session, book)
        
        if not new_book:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Failed to create book"
            )
        
        return new_book
        
    except HTTPException:
        raise  
        
    except ValueError as e:  
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An unexpected error occurred: {str(e)}"
        )


@book_router.patch('/{book_id}', response_model=Book)
async def update_book(
    book_uid: str, 
    bookUpdate: BookUpdate, 
    session: AsyncSession = Depends(get_session)
) -> Book:
    try:
        updated_book = await book_service.update_book(session, book_uid, bookUpdate)
        
        if updated_book is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Book with id {book_uid} not found'
            )
        
        return updated_book
        
    except HTTPException:
        raise
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update book: {str(e)}"
        )


@book_router.delete('/{book_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    book_uid: str, 
    session: AsyncSession = Depends(get_session)
):
    try:
        deleted = await book_service.delete_book(session, book_uid)
        
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Book with uid {book_uid} not found'
            )
        
        return None  
        
    except HTTPException:
        raise 
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete book: {str(e)}"
        )