from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCode(str, Enum):
    """The SDK default error code associated with the access denied exception."""

    INVALID_GRAPH_ARN = "INVALID_GRAPH_ARN"
    INVALID_REQUEST_BODY = "INVALID_REQUEST_BODY"
    INTERNAL_ERROR = "INTERNAL_ERROR"

    __str__ = str.__str__


ErrorCodeOrStr: TypeAlias = Annotated[ErrorCode | str, open_enum_validator(ErrorCode)]
