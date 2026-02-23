from ninja import Router

from loans import loan_service
from loans.schemas import CreateLoanSchema, LoanDetailSchema, LoanSchema

router = Router()


@router.get("/loans", response=list[LoanDetailSchema])
def list_loans(request, pending: bool = False) -> list[LoanDetailSchema]:
    return loan_service.list_loans(only_pending=pending)


@router.get("/member/{member_id}/history", response=list[LoanDetailSchema])
def member_history(request, member_id: int) -> list[LoanDetailSchema]:
    return loan_service.member_history(member_id)


@router.post("/create", response=LoanSchema)
def create_loan(request, data: CreateLoanSchema) -> LoanSchema:
    return loan_service.create_loan(data)


@router.get("/{loan_id}", response=LoanSchema)
def get_loan(request, loan_id: int) -> LoanSchema:
    return loan_service.get_loan(loan_id)


@router.patch("/{loan_id}/return", response=LoanSchema)
def return_loan(loan_id: int) -> LoanSchema:
    return loan_service.return_loan(loan_id)
