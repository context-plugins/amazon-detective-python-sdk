from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelatedFindingGroupDetail(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the finding group."""


class RelatedFindingGroupDetailDict(TypedDict):
    id: NotRequired[str]
