from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class FlaggedIpAddressDetail(SdkBaseModel):
    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """IP address of the suspicious entity."""

    reason: Optional[ReasonOrStr] = Field(default=UNSET, alias="Reason")
    """Details the reason the IP address was flagged as suspicious."""


class FlaggedIpAddressDetailDict(TypedDict):
    ip_address: NotRequired[str]
    reason: NotRequired[ReasonOrStr]
