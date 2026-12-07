from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDetectiveInvestigationsApi(str, Enum):
    """The status based on the completion status of the investigation."""

    RUNNING = "RUNNING"
    FAILED = "FAILED"
    SUCCESSFUL = "SUCCESSFUL"

    __str__ = str.__str__


StatusAmazonDetectiveInvestigationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDetectiveInvestigationsApi | str, open_enum_validator(StatusAmazonDetectiveInvestigationsApi)
]
