from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account import Account, AccountDict


class GraphMembersRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the behavior graph."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Customized message text to include in the invitation email message to the invited member accounts."""

    disable_email_notification: Optional[bool] = Field(default=UNSET, alias="DisableEmailNotification")
    """if set to true, then the invited accounts do not receive email notifications. By default, this is set to false,
    and the invited accounts receive email notifications. Organization accounts in the organization behavior graph do
    not receive email notifications."""

    accounts: list[Account] = Field(alias="Accounts")
    """The list of Amazon Web Services accounts to invite or to enable. You can invite or enable up to 50 accounts at a
    time. For each invited account, the account list contains the account identifier and the Amazon Web Services account
    root user email address. For organization accounts in the organization behavior graph, the email address is not
    required."""


class GraphMembersRequestDict(TypedDict):
    graph_arn: str
    message: NotRequired[str]
    disable_email_notification: NotRequired[bool]
    accounts: list[AccountDict]
