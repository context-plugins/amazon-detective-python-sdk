from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvestigationsGetInvestigationRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The Amazon Resource Name (ARN) of the behavior graph."""

    investigation_id: str = Field(alias="InvestigationId")
    """The investigation ID of the investigation report."""


class InvestigationsGetInvestigationRequestDict(TypedDict):
    graph_arn: str
    investigation_id: str
