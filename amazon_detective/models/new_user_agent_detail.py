from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NewUserAgentDetail(SdkBaseModel):
    user_agent: Optional[str] = Field(default=UNSET, alias="UserAgent")
    """New user agent which accessed the resource."""

    is_new_for_entire_account: Optional[bool] = Field(default=UNSET, alias="IsNewForEntireAccount")
    """Checks if the user agent is new for the entire account."""


class NewUserAgentDetailDict(TypedDict):
    user_agent: NotRequired[str]
    is_new_for_entire_account: NotRequired[bool]
