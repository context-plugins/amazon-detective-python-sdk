from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.entity_type import EntityTypeOrStr
from .enums.severity import SeverityOrStr
from .enums.state import StateOrStr
from .enums.status_amazon_detective_investigations_api import StatusAmazonDetectiveInvestigationsApiOrStr


class GetInvestigationResponse(SdkBaseModel):
    graph_arn: Optional[str] = Field(default=UNSET, alias="GraphArn")
    """The Amazon Resource Name (ARN) of the behavior graph."""

    investigation_id: Optional[str] = Field(default=UNSET, alias="InvestigationId")
    """The investigation ID of the investigation report."""

    entity_arn: Optional[str] = Field(default=UNSET, alias="EntityArn")
    """The unique Amazon Resource Name (ARN). Detective supports IAM user ARNs and IAM role ARNs."""

    entity_type: Optional[EntityTypeOrStr] = Field(default=UNSET, alias="EntityType")
    """Type of entity. For example, Amazon Web Services accounts, such as an IAM user and/or IAM role."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The creation time of the investigation report in UTC time stamp format."""

    scope_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScopeStartTime")
    """The start date and time used to set the scope time within which you want to generate the investigation report.
    The value is an UTC ISO8601 formatted string. For example, 2021-08-18T16:35:56.284Z."""

    scope_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScopeEndTime")
    """The data and time when the investigation began. The value is an UTC ISO8601 formatted string. For example,
    2021-08-18T16:35:56.284Z."""

    status: Optional[StatusAmazonDetectiveInvestigationsApiOrStr] = Field(default=UNSET, alias="Status")
    """The status based on the completion status of the investigation."""

    severity: Optional[SeverityOrStr] = Field(default=UNSET, alias="Severity")
    """The severity assigned is based on the likelihood and impact of the indicators of compromise discovered in the
    investigation."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The current state of the investigation. An archived investigation indicates that you have completed reviewing the
    investigation."""


class GetInvestigationResponseDict(TypedDict):
    graph_arn: NotRequired[str]
    investigation_id: NotRequired[str]
    entity_arn: NotRequired[str]
    entity_type: NotRequired[EntityTypeOrStr]
    created_time: NotRequired[RFC3339DateTime]
    scope_start_time: NotRequired[RFC3339DateTime]
    scope_end_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAmazonDetectiveInvestigationsApiOrStr]
    severity: NotRequired[SeverityOrStr]
    state: NotRequired[StateOrStr]
