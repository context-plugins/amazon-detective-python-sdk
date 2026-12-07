from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OrgsEnableAdminAccountRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The Amazon Web Services account identifier of the account to designate as the Detective administrator account for
    the organization."""


class OrgsEnableAdminAccountRequestDict(TypedDict):
    account_id: str
