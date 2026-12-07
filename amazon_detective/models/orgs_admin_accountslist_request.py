from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrgsAdminAccountslistRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """For requests to get the next page of results, the pagination token that was returned with the previous set of
    results. The initial request does not include a pagination token."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return."""


class OrgsAdminAccountslistRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
