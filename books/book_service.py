from django.shortcuts import get_object_or_404
from ninja.errors import HttpError

from books.models import Book
from books.schemas import CreateBook, UpdateBook


def list_books() -> list[Book]:
    return Book.objects.all()


def create_book(data: CreateBook) -> Book:
    book = Book.objects.create(**data.dict())
    return book


def get_book_by_id(book_id: int) -> Book:
    return get_object_or_404(Book, id=book_id)


def update_book(book_id: int, data: UpdateBook) -> Book:
    book = get_object_or_404(Book, id=book_id)
    for field, value in data.dict().items():
        setattr(book, field, value)
    book.save()
    return book


def delete_book(book_id: int) -> None:
    book = get_object_or_404(Book, id=book_id)
    book.delete()


def update_book_inventory(book_id: int, quantity: int) -> Book:
    book = get_object_or_404(Book, id=book_id)
    if book.inventory + quantity < 0:
        raise HttpError(
            status_code=400,
            message=f"Cannot reduce inventory below zero for book '{book.title}'.",
        )
    book.inventory += quantity
    book.save()
    return book
