from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.datasource_package_ingest_state import DatasourcePackageIngestStateOrStr
from .timestamp_for_collection import TimestampForCollection, TimestampForCollectionDict


class DatasourcePackageIngestDetail(SdkBaseModel):
    datasource_package_ingest_state: Optional[DatasourcePackageIngestStateOrStr] = Field(
        default=UNSET, alias="DatasourcePackageIngestState"
    )
    """Details on which data source packages are ingested for a member account."""

    last_ingest_state_change: Optional[dict[str, TimestampForCollection]] = Field(
        default=UNSET, alias="LastIngestStateChange"
    )
    """The date a data source package was enabled for this account"""


class DatasourcePackageIngestDetailDict(TypedDict):
    datasource_package_ingest_state: NotRequired[DatasourcePackageIngestStateOrStr]
    last_ingest_state_change: NotRequired[dict[str, TimestampForCollectionDict]]
