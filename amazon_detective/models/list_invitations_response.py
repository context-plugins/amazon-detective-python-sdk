from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member_detail import MemberDetail, MemberDetailDict


class ListInvitationsResponse(SdkBaseModel):
    invitations: Optional[list[MemberDetail]] = Field(default=UNSET, alias="Invitations")
    """The list of behavior graphs for which the member account has open or accepted invitations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are more behavior graphs remaining in the results, then this is the pagination token to use to request
    the next page of behavior graphs."""


class ListInvitationsResponseDict(TypedDict):
    invitations: NotRequired[list[MemberDetailDict]]
    next_token: NotRequired[str]
