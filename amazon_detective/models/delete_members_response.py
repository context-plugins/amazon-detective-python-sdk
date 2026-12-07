from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class DeleteMembersResponse(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="AccountIds")
    """The list of Amazon Web Services account identifiers for the member accounts that Detective successfully removed
    from the behavior graph."""

    unprocessed_accounts: Optional[list[UnprocessedAccount]] = Field(default=UNSET, alias="UnprocessedAccounts")
    """The list of member accounts that Detective was not able to remove from the behavior graph. For each member
    account, provides the reason that the deletion could not be processed."""


class DeleteMembersResponseDict(TypedDict):
    account_ids: NotRequired[list[str]]
    unprocessed_accounts: NotRequired[list[UnprocessedAccountDict]]
