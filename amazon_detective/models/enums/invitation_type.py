from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InvitationType(str, Enum):
    """The type of behavior graph membership. For an organization account in the organization behavior graph, the type
    is ORGANIZATION. For an account that was invited to a behavior graph, the type is INVITATION."""

    INVITATION = "INVITATION"
    ORGANIZATION = "ORGANIZATION"

    __str__ = str.__str__


InvitationTypeOrStr: TypeAlias = Annotated[InvitationType | str, open_enum_validator(InvitationType)]
