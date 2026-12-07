from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInvestigationDetail(str, Enum):
    """Status based on the completion status of the investigation."""

    RUNNING = "RUNNING"
    FAILED = "FAILED"
    SUCCESSFUL = "SUCCESSFUL"

    __str__ = str.__str__


StatusInvestigationDetailOrStr: TypeAlias = Annotated[
    StatusInvestigationDetail | str, open_enum_validator(StatusInvestigationDetail)
]
