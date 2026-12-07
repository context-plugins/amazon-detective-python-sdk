from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NewGeolocationDetail(SdkBaseModel):
    location: Optional[str] = Field(default=UNSET, alias="Location")
    """Location where the resource was accessed."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """IP address using which the resource was accessed."""

    is_new_for_entire_account: Optional[bool] = Field(default=UNSET, alias="IsNewForEntireAccount")
    """Checks if the geolocation is new for the entire account."""


class NewGeolocationDetailDict(TypedDict):
    location: NotRequired[str]
    ip_address: NotRequired[str]
    is_new_for_entire_account: NotRequired[bool]
