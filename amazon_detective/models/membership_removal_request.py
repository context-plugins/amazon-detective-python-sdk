from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MembershipRemovalRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the behavior graph to remove the member account from. The member account's member status in the
    behavior graph must be ENABLED."""


class MembershipRemovalRequestDict(TypedDict):
    graph_arn: str
