from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TtPsObservedDetail(SdkBaseModel):
    tactic: Optional[str] = Field(default=UNSET, alias="Tactic")
    """The tactic used, identified by the investigation."""

    technique: Optional[str] = Field(default=UNSET, alias="Technique")
    """The technique used, identified by the investigation."""

    procedure: Optional[str] = Field(default=UNSET, alias="Procedure")
    """The procedure used, identified by the investigation."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address where the tactics, techniques, and procedure (TTP) was observed."""

    api_name: Optional[str] = Field(default=UNSET, alias="APIName")
    """The name of the API where the tactics, techniques, and procedure (TTP) was observed."""

    api_success_count: Optional[int] = Field(default=UNSET, alias="APISuccessCount")
    """The total number of successful API requests."""

    api_failure_count: Optional[int] = Field(default=UNSET, alias="APIFailureCount")
    """The total number of failed API requests."""


class TtPsObservedDetailDict(TypedDict):
    tactic: NotRequired[str]
    technique: NotRequired[str]
    procedure: NotRequired[str]
    ip_address: NotRequired[str]
    api_name: NotRequired[str]
    api_success_count: NotRequired[int]
    api_failure_count: NotRequired[int]
