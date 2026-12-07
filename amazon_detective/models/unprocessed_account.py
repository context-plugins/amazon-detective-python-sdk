from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnprocessedAccount(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account identifier of the member account that was not processed."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """The reason that the member account request could not be processed."""


class UnprocessedAccountDict(TypedDict):
    account_id: NotRequired[str]
    reason: NotRequired[str]
