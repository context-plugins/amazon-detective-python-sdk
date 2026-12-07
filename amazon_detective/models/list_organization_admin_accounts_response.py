from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .administrator import Administrator, AdministratorDict


class ListOrganizationAdminAccountsResponse(SdkBaseModel):
    administrators: Optional[list[Administrator]] = Field(default=UNSET, alias="Administrators")
    """The list of Detective administrator accounts."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are more accounts remaining in the results, then this is the pagination token to use to request the next
    page of accounts."""


class ListOrganizationAdminAccountsResponseDict(TypedDict):
    administrators: NotRequired[list[AdministratorDict]]
    next_token: NotRequired[str]
