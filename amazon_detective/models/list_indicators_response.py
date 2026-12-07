from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .indicator import Indicator, IndicatorDict


class ListIndicatorsResponse(SdkBaseModel):
    graph_arn: Optional[str] = Field(default=UNSET, alias="GraphArn")
    """The Amazon Resource Name (ARN) of the behavior graph."""

    investigation_id: Optional[str] = Field(default=UNSET, alias="InvestigationId")
    """The investigation ID of the investigation report."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Lists if there are more results available. The value of nextToken is a unique pagination token for each page.
    Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged. Each
    pagination token expires after 24 hours. Using an expired pagination token will return a Validation Exception
    error."""

    indicators: Optional[list[Indicator]] = Field(default=UNSET, alias="Indicators")
    """Lists the indicators of compromise."""


class ListIndicatorsResponseDict(TypedDict):
    graph_arn: NotRequired[str]
    investigation_id: NotRequired[str]
    next_token: NotRequired[str]
    indicators: NotRequired[list[IndicatorDict]]
