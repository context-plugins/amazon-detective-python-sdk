from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class InvestigationsStartInvestigationRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The Amazon Resource Name (ARN) of the behavior graph."""

    entity_arn: str = Field(alias="EntityArn")
    """The unique Amazon Resource Name (ARN) of the IAM user and IAM role."""

    scope_start_time: RFC3339DateTime = Field(alias="ScopeStartTime")
    """The data and time when the investigation began. The value is an UTC ISO8601 formatted string. For example,
    2021-08-18T16:35:56.284Z."""

    scope_end_time: RFC3339DateTime = Field(alias="ScopeEndTime")
    """The data and time when the investigation ended. The value is an UTC ISO8601 formatted string. For example,
    2021-08-18T16:35:56.284Z."""


class InvestigationsStartInvestigationRequestDict(TypedDict):
    graph_arn: str
    entity_arn: str
    scope_start_time: RFC3339DateTime
    scope_end_time: RFC3339DateTime
