from typing import Optional

from ninja import ModelSchema, Schema

from members.models import Member


class MemberSchema(ModelSchema):
    class Meta:
        model = Member
        fields = [
            "name",
            "email",
            "joined_date",
        ]


class CreateMember(Schema):
    name: str
    email: str


class UpdateMember(Schema):
    name: Optional[str]
    email: Optional[str]
