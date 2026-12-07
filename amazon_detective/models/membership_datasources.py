from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .timestamp_for_collection import TimestampForCollection, TimestampForCollectionDict


class MembershipDatasources(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The account identifier of the Amazon Web Services account."""

    graph_arn: Optional[str] = Field(default=UNSET, alias="GraphArn")
    """The ARN of the organization behavior graph."""

    datasource_package_ingest_history: Optional[dict[str, TimestampForCollection]] = Field(
        default=UNSET, alias="DatasourcePackageIngestHistory"
    )
    """Details on when a data source package was added to a behavior graph."""


class MembershipDatasourcesDict(TypedDict):
    account_id: NotRequired[str]
    graph_arn: NotRequired[str]
    datasource_package_ingest_history: NotRequired[dict[str, TimestampForCollectionDict]]
