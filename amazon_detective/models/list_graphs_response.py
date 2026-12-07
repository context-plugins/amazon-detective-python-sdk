from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .graph import Graph, GraphDict


class ListGraphsResponse(SdkBaseModel):
    graph_list: Optional[list[Graph]] = Field(default=UNSET, alias="GraphList")
    """A list of behavior graphs that the account is an administrator account for."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are more behavior graphs remaining in the results, then this is the pagination token to use to request
    the next page of behavior graphs."""


class ListGraphsResponseDict(TypedDict):
    graph_list: NotRequired[list[GraphDict]]
    next_token: NotRequired[str]
