from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .membership_datasources import MembershipDatasources, MembershipDatasourcesDict
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class BatchGetGraphMemberDatasourcesResponse(SdkBaseModel):
    member_datasources: Optional[list[MembershipDatasources]] = Field(default=UNSET, alias="MemberDatasources")
    """Details on the status of data source packages for members of the behavior graph."""

    unprocessed_accounts: Optional[list[UnprocessedAccount]] = Field(default=UNSET, alias="UnprocessedAccounts")
    """Accounts that data source package information could not be retrieved for."""


class BatchGetGraphMemberDatasourcesResponseDict(TypedDict):
    member_datasources: NotRequired[list[MembershipDatasourcesDict]]
    unprocessed_accounts: NotRequired[list[UnprocessedAccountDict]]
