from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Administrator(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account identifier of the Detective administrator account for the organization."""

    graph_arn: Optional[str] = Field(default=UNSET, alias="GraphArn")
    """The ARN of the organization behavior graph."""

    delegation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DelegationTime")
    """The date and time when the Detective administrator account was enabled. The value is an ISO8601 formatted string.
    For example, 2021-08-18T16:35:56.284Z."""


class AdministratorDict(TypedDict):
    account_id: NotRequired[str]
    graph_arn: NotRequired[str]
    delegation_time: NotRequired[RFC3339DateTime]
