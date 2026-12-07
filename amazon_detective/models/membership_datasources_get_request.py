from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MembershipDatasourcesGetRequest(SdkBaseModel):
    graph_arns: list[str] = Field(alias="GraphArns")
    """The ARN of the behavior graph."""


class MembershipDatasourcesGetRequestDict(TypedDict):
    graph_arns: list[str]
