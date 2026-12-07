from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SubErrorCode(str, Enum):
    """The error code associated with the access denied exception."""

    INVALID_GRAPH_ARN = "INVALID_GRAPH_ARN"
    INVALID_REQUEST_BODY = "INVALID_REQUEST_BODY"
    INTERNAL_ERROR = "INTERNAL_ERROR"

    __str__ = str.__str__


SubErrorCodeOrStr: TypeAlias = Annotated[SubErrorCode | str, open_enum_validator(SubErrorCode)]
