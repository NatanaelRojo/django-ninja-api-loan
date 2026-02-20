from ninja import NinjaAPI

from books.api import router as books_router
from loans.api import router as loan_router
from members.api import router as members_router

api = NinjaAPI(
    title="Lending API",
    description="A simple API built with Django Ninja",
    version="1.0.0",
)

api.add_router("/books/", books_router)
api.add_router("/loans/", loan_router)
api.add_router("/members/", members_router)
