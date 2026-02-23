from datetime import date
from typing import Optional

from ninja import Schema

from books.schemas import BookSchema
from members.schemas import MemberSchema


class LoanSchema(Schema):
    # book_id: int
    # member_id: int
    book: BookSchema
    member: MemberSchema
    return_date: Optional[date]


class CreateLoanSchema(Schema):
    book_id: int
    member_id: int
    return_date: Optional[date]


class UpdateLoanSchema(Schema):
    book_id: int
    member_id: int
    return_date: Optional[date]


class LoanDetailSchema(Schema):
    book: BookSchema
    member: MemberSchema
    loan_date: date
    return_date: Optional[date]
