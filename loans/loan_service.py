from django.utils import timezone
from django.shortcuts import get_object_or_404
from ninja.errors import HttpError

from books import book_service
from books.models import Book
from loans.models import Loan
from loans.schemas import CreateLoanSchema, LoanSchema
from members.models import Member


def list_loans() -> list[LoanSchema]:
    loans = Loan.objects.all()
    return [LoanSchema.from_orm(loan) for loan in loans]


def get_loan(loan_id: int) -> LoanSchema:
    loan: Loan = get_object_or_404(Loan, id=loan_id)
    return loan


def create_loan(data: CreateLoanSchema) -> Loan:
    book: Book = get_object_or_404(Book, id=data.book_id)
    member: Member = get_object_or_404(Member, id=data.member_id)
    if book.inventory <= 0:
        raise HttpError(
            status_code=400,
            message=f"The book '{book.title}' is currently out of stock.",
        )book_service.update_book_inventory(book.id, -1)
    loan = Loan.objects.create(book=book, member=member, return_date=data.returned_date)
    return loan

def return_loan(loan_id: int) -> Loan:
    loan = get_object_or_404(Loan, id=loan_id)
    if loan.return_date is not None:
        raise HttpError(
            status_code=400,
            message=f"The loan with id '{loan_id}' has already been returned.",
        )
        loan.return_date = timezone.now().date()
    loan.save()
    book_service.update_book_inventory(loan.book.id, 1)
    return loan
