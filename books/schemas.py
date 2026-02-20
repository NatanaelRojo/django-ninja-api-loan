from ninja import ModelSchema, Schema
from typing import Optional

from .models import Book


class BookSchema(ModelSchema):
    class Meta:
        model = Book
        fields = [
            "title",
            "author",
            "isbn",
            "inventory",
        ]


class CreateBook(Schema):
    title: str
    author: str
    isbn: str
    inventory: int


class UpdateBook(Schema):
    title: Optional[str]
    author: Optional[str]
    isbn: Optional[str]
    inventory: Optional[int]
