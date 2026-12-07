from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NewAsoDetail(SdkBaseModel):
    aso: Optional[str] = Field(default=UNSET, alias="Aso")
    """Details about the new Autonomous System Organization (ASO)."""

    is_new_for_entire_account: Optional[bool] = Field(default=UNSET, alias="IsNewForEntireAccount")
    """Checks if the Autonomous System Organization (ASO) is new for the entire account."""


class NewAsoDetailDict(TypedDict):
    aso: NotRequired[str]
    is_new_for_entire_account: NotRequired[bool]
