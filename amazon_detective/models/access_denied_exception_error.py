from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr
from .enums.sub_error_code import SubErrorCodeOrStr


class AccessDeniedExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="ErrorCode")
    """The SDK default error code associated with the access denied exception."""

    error_code_reason: Optional[str] = Field(default=UNSET, alias="ErrorCodeReason")
    """The SDK default explanation of why access was denied."""

    sub_error_code: Optional[SubErrorCodeOrStr] = Field(default=UNSET, alias="SubErrorCode")
    """The error code associated with the access denied exception."""

    sub_error_code_reason: Optional[str] = Field(default=UNSET, alias="SubErrorCodeReason")
    """An explanation of why access was denied."""


class AccessDeniedExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    error_code: NotRequired[ErrorCodeOrStr]
    error_code_reason: NotRequired[str]
    sub_error_code: NotRequired[SubErrorCodeOrStr]
    sub_error_code_reason: NotRequired[str]
