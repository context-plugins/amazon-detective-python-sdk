from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member_detail import MemberDetail, MemberDetailDict
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class GetMembersResponse(SdkBaseModel):
    member_details: Optional[list[MemberDetail]] = Field(default=UNSET, alias="MemberDetails")
    """The member account details that Detective is returning in response to the request."""

    unprocessed_accounts: Optional[list[UnprocessedAccount]] = Field(default=UNSET, alias="UnprocessedAccounts")
    """The requested member accounts for which Detective was unable to return member details. For each account, provides
    the reason why the request could not be processed."""


class GetMembersResponseDict(TypedDict):
    member_details: NotRequired[list[MemberDetailDict]]
    unprocessed_accounts: NotRequired[list[UnprocessedAccountDict]]
