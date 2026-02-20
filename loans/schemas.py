from datetime import date
from typing import Optional

from ninja import Schema


class LoanSchema(Schema):
    book_id: int
    member_id: int
    return_date: Optional[date]


class CreateLoanSchema(Schema):
    book_id: int
    member_id: int
    returned_date: Optional[date]


class UpdateLoanSchema(Schema):
    book_id: int
    member_id: int
    returned_date: Optional[date]
