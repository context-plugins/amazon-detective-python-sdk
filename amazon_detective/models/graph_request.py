from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GraphRequest(SdkBaseModel):
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags to assign to the new behavior graph. You can add up to 50 tags. For each tag, you provide the tag key
    and the tag value. Each tag key can contain up to 128 characters. Each tag value can contain up to 256
    characters."""


class GraphRequestDict(TypedDict):
    tags: NotRequired[dict[str, str]]
