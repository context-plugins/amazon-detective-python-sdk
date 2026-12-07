from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member_detail import MemberDetail, MemberDetailDict
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class CreateMembersResponse(SdkBaseModel):
    members: Optional[list[MemberDetail]] = Field(default=UNSET, alias="Members")
    """The set of member account invitation or enablement requests that Detective was able to process. This includes
    accounts that are being verified, that failed verification, and that passed verification and are being sent an
    invitation or are being enabled."""

    unprocessed_accounts: Optional[list[UnprocessedAccount]] = Field(default=UNSET, alias="UnprocessedAccounts")
    """The list of accounts for which Detective was unable to process the invitation or enablement request. For each
    account, the list provides the reason why the request could not be processed. The list includes accounts that are
    already member accounts in the behavior graph."""


class CreateMembersResponseDict(TypedDict):
    members: NotRequired[list[MemberDetailDict]]
    unprocessed_accounts: NotRequired[list[UnprocessedAccountDict]]
