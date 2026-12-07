from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .membership_datasources import MembershipDatasources, MembershipDatasourcesDict
from .unprocessed_graph import UnprocessedGraph, UnprocessedGraphDict


class BatchGetMembershipDatasourcesResponse(SdkBaseModel):
    membership_datasources: Optional[list[MembershipDatasources]] = Field(default=UNSET, alias="MembershipDatasources")
    """Details on the data source package history for an member of the behavior graph."""

    unprocessed_graphs: Optional[list[UnprocessedGraph]] = Field(default=UNSET, alias="UnprocessedGraphs")
    """Graphs that data source package information could not be retrieved for."""


class BatchGetMembershipDatasourcesResponseDict(TypedDict):
    membership_datasources: NotRequired[list[MembershipDatasourcesDict]]
    unprocessed_graphs: NotRequired[list[UnprocessedGraphDict]]
