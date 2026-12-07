from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvitationRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the behavior graph that the member account is accepting the invitation for. The member account status
    in the behavior graph must be INVITED."""


class InvitationRequestDict(TypedDict):
    graph_arn: str
