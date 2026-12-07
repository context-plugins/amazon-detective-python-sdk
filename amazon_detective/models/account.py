from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Account(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The account identifier of the Amazon Web Services account."""

    email_address: str = Field(alias="EmailAddress")
    """The Amazon Web Services account root user email address for the Amazon Web Services account."""


class AccountDict(TypedDict):
    account_id: str
    email_address: str
