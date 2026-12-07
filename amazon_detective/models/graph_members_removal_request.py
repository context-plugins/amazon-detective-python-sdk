from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GraphMembersRemovalRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the behavior graph to remove members from."""

    account_ids: list[str] = Field(alias="AccountIds")
    """The list of Amazon Web Services account identifiers for the member accounts to remove from the behavior graph.
    You can remove up to 50 member accounts at a time."""


class GraphMembersRemovalRequestDict(TypedDict):
    graph_arn: str
    account_ids: list[str]
