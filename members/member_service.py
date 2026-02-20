from django.shortcuts import get_object_or_404

from members.models import Member
from members.schemas import CreateMember, UpdateMember


def list_members() -> list[Member]:
    return Member.objects.all()


def create_member(data: CreateMember) -> Member:
    member = Member.objects.create(**data.dict())
    return member


def get_member_by_id(member_id: int) -> Member:
    return get_object_or_404(Member, id=member_id)


def update_member(member_id: int, data: UpdateMember) -> Member:
    member = get_object_or_404(Member, id=member_id)
    for field, value in data.dict().items():
        setattr(member, field, value)
    member.save()
    return member


def delete_member(member_id: int) -> None:
    member = get_object_or_404(Member, id=member_id)
    member.delete()
