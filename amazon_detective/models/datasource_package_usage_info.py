from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DatasourcePackageUsageInfo(SdkBaseModel):
    volume_usage_in_bytes: Optional[int] = Field(default=UNSET, alias="VolumeUsageInBytes")
    """Total volume of data in bytes per day ingested for a given data source package."""

    volume_usage_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="VolumeUsageUpdateTime")
    """The data and time when the member account data volume was last updated. The value is an ISO8601 formatted string.
    For example, 2021-08-18T16:35:56.284Z."""


class DatasourcePackageUsageInfoDict(TypedDict):
    volume_usage_in_bytes: NotRequired[int]
    volume_usage_update_time: NotRequired[RFC3339DateTime]
