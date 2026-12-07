from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImpossibleTravelDetail(SdkBaseModel):
    starting_ip_address: Optional[str] = Field(default=UNSET, alias="StartingIpAddress")
    """IP address where the resource was first used in the impossible travel."""

    ending_ip_address: Optional[str] = Field(default=UNSET, alias="EndingIpAddress")
    """IP address where the resource was last used in the impossible travel."""

    starting_location: Optional[str] = Field(default=UNSET, alias="StartingLocation")
    """Location where the resource was first used in the impossible travel."""

    ending_location: Optional[str] = Field(default=UNSET, alias="EndingLocation")
    """Location where the resource was last used in the impossible travel."""

    hourly_time_delta: Optional[int] = Field(default=UNSET, alias="HourlyTimeDelta")
    """Returns the time difference between the first and last timestamp the resource was used."""


class ImpossibleTravelDetailDict(TypedDict):
    starting_ip_address: NotRequired[str]
    ending_ip_address: NotRequired[str]
    starting_location: NotRequired[str]
    ending_location: NotRequired[str]
    hourly_time_delta: NotRequired[int]
