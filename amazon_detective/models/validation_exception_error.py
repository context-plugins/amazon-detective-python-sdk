from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_variant_ytrbxl import ErrorCodeVariantYtrbxlOrStr


class ValidationExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    error_code: Optional[ErrorCodeVariantYtrbxlOrStr] = Field(default=UNSET, alias="ErrorCode")
    """The error code associated with the validation failure."""

    error_code_reason: Optional[str] = Field(default=UNSET, alias="ErrorCodeReason")
    """An explanation of why validation failed."""


class ValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    error_code: NotRequired[ErrorCodeVariantYtrbxlOrStr]
    error_code_reason: NotRequired[str]
