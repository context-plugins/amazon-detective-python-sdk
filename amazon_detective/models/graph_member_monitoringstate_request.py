from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GraphMemberMonitoringstateRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the behavior graph."""

    account_id: str = Field(alias="AccountId")
    """The account ID of the member account to try to enable. The account must be an invited member account with a
    status of ACCEPTED_BUT_DISABLED."""


class GraphMemberMonitoringstateRequestDict(TypedDict):
    graph_arn: str
    account_id: str
