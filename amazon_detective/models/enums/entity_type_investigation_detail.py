from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityTypeInvestigationDetail(str, Enum):
    """Type of entity. For example, Amazon Web Services accounts, such as IAM user and role."""

    IAM_ROLE = "IAM_ROLE"
    IAM_USER = "IAM_USER"

    __str__ = str.__str__


EntityTypeInvestigationDetailOrStr: TypeAlias = Annotated[
    EntityTypeInvestigationDetail | str, open_enum_validator(EntityTypeInvestigationDetail)
]
