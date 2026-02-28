from sqlmodel.ext.asyncio.session import AsyncSession
from .schema import BookCreation, BookUpdate
from sqlmodel import select, desc
from .models import Book



class BookService:
    async def get_all_books(self, session: AsyncSession):
        try:
            statement = select(Book).order_by(desc(Book.created_at))
            result = await session.exec(statement)
            return result.all()
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to fetch books from database"
            )
    

    async def get_book_by_uid(self, session: AsyncSession, uid: str):
        try:
            statement = select(Book).where(Book.uid == uid)
            result = await session.exec(statement)
            book = result.first()
            return book if book is not None else None
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to fetch book with uid {uid}"
            )


    async def create_book(self, session: AsyncSession, book_data: BookCreation):
        try:
            new_book = Book(**book_data.model_dump())
            session.add(new_book)
            await session.commit()
            await session.refresh(new_book)
            return new_book
        except IntegrityError as e:  # ← Catch this!
                await session.rollback()
                print(f"Database error: {e.orig}")  # ← Check logs for details
                raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Book with this ISBN or title already exists"
            )
        except Exception as e:
            await session.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create book"
            )


    async def update_book(self, session: AsyncSession, uid: str, bookUpdate_data: BookUpdate):
        try:
            book_data_update = await self.get_book_by_uid(session, uid)
            
            if book_data_update is None:
                return None
            
          
            update_data = bookUpdate_data.model_dump(exclude_unset=True)
            
            for key, value in update_data.items():
                setattr(book_data_update, key, value)
            
            session.add(book_data_update)
            await session.commit()
            await session.refresh(book_data_update)
            return book_data_update
            
        except HTTPException:
            raise  
        except IntegrityError:
            await session.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Update violates unique constraints"
            )
        except Exception as e:
            await session.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to update book"
            )

            
    async def delete_book(self, session: AsyncSession, uid: str):
        try:
            book_to_delete = await self.get_book_by_uid(session, uid)
            
            if book_to_delete is None:
                return False
            
            await session.delete(book_to_delete)
            await session.commit()
            return True
            
        except HTTPException:
            raise 
        except Exception as e:
            await session.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to delete book"
            )