from ninja import Router

from members import member_service
from members.schemas import CreateMember, MemberSchema, UpdateMember

router = Router()


@router.get("/", response=list[MemberSchema])
def list_members(request) -> list[MemberSchema]:
    return member_service.list_members()


@router.post("/create", response=MemberSchema)
def create_member(request, data: CreateMember) -> MemberSchema:
    return member_service.create_member(data)


@router.get("/{member_id}", response=MemberSchema)
def get_member(request, member_id: int) -> MemberSchema:
    return member_service.get_member(member_id)


@router.put("/{member_id}", response=MemberSchema)
def update_member(request, member_id: int, data: UpdateMember) -> MemberSchema:
    return member_service.update_member(member_id, data)


@router.delete("/{member_id}")
def delete_member(request, member_id: int):
    member_service.delete_member(member_id)
    return {"message": "Member deleted successfully"}
