from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_criteria import FilterCriteria, FilterCriteriaDict
from .sort_criteria import SortCriteria, SortCriteriaDict


class InvestigationsListInvestigationsRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The Amazon Resource Name (ARN) of the behavior graph."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Lists if there are more results available. The value of nextToken is a unique pagination token for each page.
    Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged. Each
    pagination token expires after 24 hours. Using an expired pagination token will return a Validation Exception
    error."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Lists the maximum number of investigations in a page."""

    filter_criteria: Optional[FilterCriteria] = Field(default=UNSET, alias="FilterCriteria")
    sort_criteria: Optional[SortCriteria] = Field(default=UNSET, alias="SortCriteria")


class InvestigationsListInvestigationsRequestDict(TypedDict):
    graph_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filter_criteria: NotRequired[FilterCriteriaDict]
    sort_criteria: NotRequired[SortCriteriaDict]
