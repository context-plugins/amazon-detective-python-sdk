from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnprocessedGraph(SdkBaseModel):
    graph_arn: Optional[str] = Field(default=UNSET, alias="GraphArn")
    """The ARN of the organization behavior graph."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """The reason data source package information could not be processed for a behavior graph."""


class UnprocessedGraphDict(TypedDict):
    graph_arn: NotRequired[str]
    reason: NotRequired[str]
