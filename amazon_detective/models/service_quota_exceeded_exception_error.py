from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    resources: Optional[list[str]] = Field(default=UNSET, alias="Resources")
    """The type of resource that has exceeded the service quota."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resources: NotRequired[list[str]]
