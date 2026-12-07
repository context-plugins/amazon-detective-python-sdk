from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member_detail import MemberDetail, MemberDetailDict


class ListMembersResponse(SdkBaseModel):
    member_details: Optional[list[MemberDetail]] = Field(default=UNSET, alias="MemberDetails")
    """The list of member accounts in the behavior graph. For invited accounts, the results include member accounts that
    did not pass verification and member accounts that have not yet accepted the invitation to the behavior graph. The
    results do not include member accounts that were removed from the behavior graph. For the organization behavior
    graph, the results do not include organization accounts that the Detective administrator account has not enabled as
    member accounts."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are more member accounts remaining in the results, then use this pagination token to request the next
    page of member accounts."""


class ListMembersResponseDict(TypedDict):
    member_details: NotRequired[list[MemberDetailDict]]
    next_token: NotRequired[str]
