from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityType(str, Enum):
    """Type of entity. For example, Amazon Web Services accounts, such as an IAM user and/or IAM role."""

    IAM_ROLE = "IAM_ROLE"
    IAM_USER = "IAM_USER"

    __str__ = str.__str__


EntityTypeOrStr: TypeAlias = Annotated[EntityType | str, open_enum_validator(EntityType)]
