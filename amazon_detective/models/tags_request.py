from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str] = Field(alias="Tags")
    """The tags to assign to the behavior graph. You can add up to 50 tags. For each tag, you provide the tag key and
    the tag value. Each tag key can contain up to 128 characters. Each tag value can contain up to 256 characters."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
