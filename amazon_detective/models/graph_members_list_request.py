from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GraphMembersListRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the behavior graph for which to retrieve the list of member accounts."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """For requests to retrieve the next page of member account results, the pagination token that was returned with the
    previous page of results. The initial request does not include a pagination token."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of member accounts to include in the response. The total must be less than the overall limit
    on the number of results to return, which is currently 200."""


class GraphMembersListRequestDict(TypedDict):
    graph_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
