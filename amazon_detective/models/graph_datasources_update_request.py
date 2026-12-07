from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.datasource_package import DatasourcePackageOrStr


class GraphDatasourcesUpdateRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the behavior graph."""

    datasource_packages: list[DatasourcePackageOrStr] = Field(alias="DatasourcePackages")
    """The data source package to start for the behavior graph."""


class GraphDatasourcesUpdateRequestDict(TypedDict):
    graph_arn: str
    datasource_packages: list[DatasourcePackageOrStr]
