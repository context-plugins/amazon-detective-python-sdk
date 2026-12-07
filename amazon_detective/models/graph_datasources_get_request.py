from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GraphDatasourcesGetRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the behavior graph."""

    account_ids: list[str] = Field(alias="AccountIds")
    """The list of Amazon Web Services accounts to get data source package information on."""


class GraphDatasourcesGetRequestDict(TypedDict):
    graph_arn: str
    account_ids: list[str]
