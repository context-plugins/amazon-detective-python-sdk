from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GraphsListRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """For requests to get the next page of results, the pagination token that was returned with the previous set of
    results. The initial request does not include a pagination token."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of graphs to return at a time. The total must be less than the overall limit on the number of
    results to return, which is currently 200."""


class GraphsListRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
