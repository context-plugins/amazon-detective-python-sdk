from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GraphMembersGetRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the behavior graph for which to request the member details."""

    account_ids: list[str] = Field(alias="AccountIds")
    """The list of Amazon Web Services account identifiers for the member account for which to return member details.
    You can request details for up to 50 member accounts at a time. You cannot use GetMembers to retrieve information
    about member accounts that were removed from the behavior graph."""


class GraphMembersGetRequestDict(TypedDict):
    graph_arn: str
    account_ids: list[str]
