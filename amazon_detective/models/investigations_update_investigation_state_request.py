from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state_variant_iuhtwm import StateVariantIuhtwmOrStr


class InvestigationsUpdateInvestigationStateRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The Amazon Resource Name (ARN) of the behavior graph."""

    investigation_id: str = Field(alias="InvestigationId")
    """The investigation ID of the investigation report."""

    state: StateVariantIuhtwmOrStr = Field(alias="State")
    """The current state of the investigation. An archived investigation indicates you have completed reviewing the
    investigation."""


class InvestigationsUpdateInvestigationStateRequestDict(TypedDict):
    graph_arn: str
    investigation_id: str
    state: StateVariantIuhtwmOrStr
