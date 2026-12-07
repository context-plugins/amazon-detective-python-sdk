from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TimestampForCollection(SdkBaseModel):
    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The data and time when data collection began for a source package. The value is an ISO8601 formatted string. For
    example, 2021-08-18T16:35:56.284Z."""


class TimestampForCollectionDict(TypedDict):
    timestamp: NotRequired[RFC3339DateTime]
