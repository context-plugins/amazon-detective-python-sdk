from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Graph(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the behavior graph."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The date and time that the behavior graph was created. The value is an ISO8601 formatted string. For example,
    2021-08-18T16:35:56.284Z."""


class GraphDict(TypedDict):
    arn: NotRequired[str]
    created_time: NotRequired[RFC3339DateTime]
