from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvitationRemovalRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the behavior graph to reject the invitation to. The member account's current member status in the
    behavior graph must be INVITED."""


class InvitationRemovalRequestDict(TypedDict):
    graph_arn: str
