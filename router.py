from fastapi import APIRouter
from schemas import AddBookSchema
from repository import BookRepository, PaginationDep

router = APIRouter(
    prefix="/books"
)



@router.post("")
async def add_book(new_book: AddBookSchema):
    book_id = await BookRepository.add_one(new_book)
    return {"ok": True, "book_id": book_id}


@router.get("")
async def get_books():
    books = await BookRepository.find_all()
    return {"books": books}