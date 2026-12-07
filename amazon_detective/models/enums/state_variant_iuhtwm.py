from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVariantIuhtwm(str, Enum):
    """The current state of the investigation. An archived investigation indicates you have completed reviewing the
    investigation."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


StateVariantIuhtwmOrStr: TypeAlias = Annotated[StateVariantIuhtwm | str, open_enum_validator(StateVariantIuhtwm)]
