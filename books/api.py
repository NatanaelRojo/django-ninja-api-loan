from ninja import Router
from typing import List

from books.models import Book

from .schemas import BookSchema, CreateBook, UpdateBook
from books import book_service

router = Router()


@router.get("/books", response=List[BookSchema])
def list_books(request) -> List[Book]:
    return book_service.list_books()


@router.post("/books", response=BookSchema)
def create_book(request, data: CreateBook) -> Book:
    return book_service.create_book(data)


@router.get("/books/{book_id}", response=BookSchema)
def get_book(request, book_id: int) -> Book:
    return book_service.get_book_by_id(book_id)


@router.put("/books/{book_id}", response=BookSchema)
def update_book(request, book_id: int, data: UpdateBook) -> Book:
    return book_service.update_book(book_id, data)


@router.delete("/books/{book_id}")
def delete_book(request, book_id: int) -> None:
    book_service.delete_book(book_id)
    return None
