from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartInvestigationResponse(SdkBaseModel):
    investigation_id: Optional[str] = Field(default=UNSET, alias="InvestigationId")
    """The investigation ID of the investigation report."""


class StartInvestigationResponseDict(TypedDict):
    investigation_id: NotRequired[str]
