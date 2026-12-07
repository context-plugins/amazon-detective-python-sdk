from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .datasource_package_ingest_detail import DatasourcePackageIngestDetail, DatasourcePackageIngestDetailDict


class ListDatasourcePackagesResponse(SdkBaseModel):
    datasource_packages: Optional[dict[str, DatasourcePackageIngestDetail]] = Field(
        default=UNSET, alias="DatasourcePackages"
    )
    """Details on the data source packages active in the behavior graph."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """For requests to get the next page of results, the pagination token that was returned with the previous set of
    results. The initial request does not include a pagination token."""


class ListDatasourcePackagesResponseDict(TypedDict):
    datasource_packages: NotRequired[dict[str, DatasourcePackageIngestDetailDict]]
    next_token: NotRequired[str]
