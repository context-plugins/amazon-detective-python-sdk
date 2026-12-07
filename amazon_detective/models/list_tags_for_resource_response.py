from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tag values that are assigned to the behavior graph. The request returns up to 50 tag values."""


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
