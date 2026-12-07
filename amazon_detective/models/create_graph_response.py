from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateGraphResponse(SdkBaseModel):
    graph_arn: Optional[str] = Field(default=UNSET, alias="GraphArn")
    """The ARN of the new behavior graph."""


class CreateGraphResponseDict(TypedDict):
    graph_arn: NotRequired[str]
