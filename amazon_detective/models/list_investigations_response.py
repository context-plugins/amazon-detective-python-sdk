from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .investigation_detail import InvestigationDetail, InvestigationDetailDict


class ListInvestigationsResponse(SdkBaseModel):
    investigation_details: Optional[list[InvestigationDetail]] = Field(default=UNSET, alias="InvestigationDetails")
    """Lists the summary of uncommon behavior or malicious activity which indicates a compromise."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Lists if there are more results available. The value of nextToken is a unique pagination token for each page.
    Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged. Each
    pagination token expires after 24 hours."""


class ListInvestigationsResponseDict(TypedDict):
    investigation_details: NotRequired[list[InvestigationDetailDict]]
    next_token: NotRequired[str]
