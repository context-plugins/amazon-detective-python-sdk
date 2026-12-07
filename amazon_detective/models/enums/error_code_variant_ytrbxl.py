from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeVariantYtrbxl(str, Enum):
    """The error code associated with the validation failure."""

    INVALID_GRAPH_ARN = "INVALID_GRAPH_ARN"
    INVALID_REQUEST_BODY = "INVALID_REQUEST_BODY"
    INTERNAL_ERROR = "INTERNAL_ERROR"

    __str__ = str.__str__


ErrorCodeVariantYtrbxlOrStr: TypeAlias = Annotated[
    ErrorCodeVariantYtrbxl | str, open_enum_validator(ErrorCodeVariantYtrbxl)
]
