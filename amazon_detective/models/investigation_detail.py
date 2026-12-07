from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.entity_type_investigation_detail import EntityTypeInvestigationDetailOrStr
from .enums.severity_investigation_detail import SeverityInvestigationDetailOrStr
from .enums.state_variant_iuhtwm import StateVariantIuhtwmOrStr
from .enums.status_investigation_detail import StatusInvestigationDetailOrStr


class InvestigationDetail(SdkBaseModel):
    investigation_id: Optional[str] = Field(default=UNSET, alias="InvestigationId")
    """The investigation ID of the investigation report."""

    severity: Optional[SeverityInvestigationDetailOrStr] = Field(default=UNSET, alias="Severity")
    """Severity based on the likelihood and impact of the indicators of compromise discovered in the investigation."""

    status: Optional[StatusInvestigationDetailOrStr] = Field(default=UNSET, alias="Status")
    """Status based on the completion status of the investigation."""

    state: Optional[StateVariantIuhtwmOrStr] = Field(default=UNSET, alias="State")
    """The current state of the investigation. An archived investigation indicates you have completed reviewing the
    investigation."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The time stamp of the creation time of the investigation report. The value is an UTC ISO8601 formatted string.
    For example, 2021-08-18T16:35:56.284Z."""

    entity_arn: Optional[str] = Field(default=UNSET, alias="EntityArn")
    """The unique Amazon Resource Name (ARN) of the IAM user and IAM role."""

    entity_type: Optional[EntityTypeInvestigationDetailOrStr] = Field(default=UNSET, alias="EntityType")
    """Type of entity. For example, Amazon Web Services accounts, such as IAM user and role."""


class InvestigationDetailDict(TypedDict):
    investigation_id: NotRequired[str]
    severity: NotRequired[SeverityInvestigationDetailOrStr]
    status: NotRequired[StatusInvestigationDetailOrStr]
    state: NotRequired[StateVariantIuhtwmOrStr]
    created_time: NotRequired[RFC3339DateTime]
    entity_arn: NotRequired[str]
    entity_type: NotRequired[EntityTypeInvestigationDetailOrStr]
