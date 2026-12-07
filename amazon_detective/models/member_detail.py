from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .datasource_package_usage_info import DatasourcePackageUsageInfo, DatasourcePackageUsageInfoDict
from .enums.datasource_package_ingest_states import DatasourcePackageIngestStatesOrStr
from .enums.disabled_reason import DisabledReasonOrStr
from .enums.invitation_type import InvitationTypeOrStr
from .enums.status import StatusOrStr


class MemberDetail(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account identifier for the member account."""

    email_address: Optional[str] = Field(default=UNSET, alias="EmailAddress")
    """The Amazon Web Services account root user email address for the member account."""

    graph_arn: Optional[str] = Field(default=UNSET, alias="GraphArn")
    """The ARN of the behavior graph."""

    master_id: Optional[str] = Field(default=UNSET, alias="MasterId")
    """The Amazon Web Services account identifier of the administrator account for the behavior graph."""

    administrator_id: Optional[str] = Field(default=UNSET, alias="AdministratorId")
    """The Amazon Web Services account identifier of the administrator account for the behavior graph."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The current membership status of the member account. The status can have one of the following values: INVITED -
    For invited accounts only. Indicates that the member was sent an invitation but has not yet responded.
    VERIFICATION_IN_PROGRESS - For invited accounts only, indicates that Detective is verifying that the account
    identifier and email address provided for the member account match. If they do match, then Detective sends the
    invitation. If the email address and account identifier don't match, then the member cannot be added to the behavior
    graph. For organization accounts in the organiza"""

    disabled_reason: Optional[DisabledReasonOrStr] = Field(default=UNSET, alias="DisabledReason")
    """For member accounts with a status of ACCEPTED_BUT_DISABLED, the reason that the member account is not enabled.
    The reason can have one of the following values: VOLUME_TOO_HIGH - Indicates that adding the member account would
    cause the data volume for the behavior graph to be too high. VOLUME_UNKNOWN - Indicates that Detective is unable to
    verify the data volume for the member account. This is usually because the member account is not enrolled in Amazon
    GuardDuty."""

    invited_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InvitedTime")
    """For invited accounts, the date and time that Detective sent the invitation to the account. The value is an
    ISO8601 formatted string. For example, 2021-08-18T16:35:56.284Z."""

    updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedTime")
    """The date and time that the member account was last updated. The value is an ISO8601 formatted string. For
    example, 2021-08-18T16:35:56.284Z."""

    volume_usage_in_bytes: Optional[int] = Field(default=UNSET, alias="VolumeUsageInBytes")
    """The data volume in bytes per day for the member account."""

    volume_usage_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="VolumeUsageUpdatedTime")
    """The data and time when the member account data volume was last updated. The value is an ISO8601 formatted string.
    For example, 2021-08-18T16:35:56.284Z."""

    percent_of_graph_utilization: Optional[float] = Field(default=UNSET, alias="PercentOfGraphUtilization")
    """The member account data volume as a percentage of the maximum allowed data volume. 0 indicates 0 percent, and 100
    indicates 100 percent. Note that this is not the percentage of the behavior graph data volume. For example, the data
    volume for the behavior graph is 80 GB per day. The maximum data volume is 160 GB per day. If the data volume for
    the member account is 40 GB per day, then PercentOfGraphUtilization is 25. It represents 25% of the maximum allowed
    data volume."""

    percent_of_graph_utilization_updated_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="PercentOfGraphUtilizationUpdatedTime"
    )
    """The date and time when the graph utilization percentage was last updated. The value is an ISO8601 formatted
    string. For example, 2021-08-18T16:35:56.284Z."""

    invitation_type: Optional[InvitationTypeOrStr] = Field(default=UNSET, alias="InvitationType")
    """The type of behavior graph membership. For an organization account in the organization behavior graph, the type
    is ORGANIZATION. For an account that was invited to a behavior graph, the type is INVITATION."""

    volume_usage_by_datasource_package: Optional[dict[str, DatasourcePackageUsageInfo]] = Field(
        default=UNSET, alias="VolumeUsageByDatasourcePackage"
    )
    """Details on the volume of usage for each data source package in a behavior graph."""

    datasource_package_ingest_states: Optional[dict[str, DatasourcePackageIngestStatesOrStr]] = Field(
        default=UNSET, alias="DatasourcePackageIngestStates"
    )
    """The state of a data source package for the behavior graph."""


class MemberDetailDict(TypedDict):
    account_id: NotRequired[str]
    email_address: NotRequired[str]
    graph_arn: NotRequired[str]
    master_id: NotRequired[str]
    administrator_id: NotRequired[str]
    status: NotRequired[StatusOrStr]
    disabled_reason: NotRequired[DisabledReasonOrStr]
    invited_time: NotRequired[RFC3339DateTime]
    updated_time: NotRequired[RFC3339DateTime]
    volume_usage_in_bytes: NotRequired[int]
    volume_usage_updated_time: NotRequired[RFC3339DateTime]
    percent_of_graph_utilization: NotRequired[float]
    percent_of_graph_utilization_updated_time: NotRequired[RFC3339DateTime]
    invitation_type: NotRequired[InvitationTypeOrStr]
    volume_usage_by_datasource_package: NotRequired[dict[str, DatasourcePackageUsageInfoDict]]
    datasource_package_ingest_states: NotRequired[dict[str, DatasourcePackageIngestStatesOrStr]]
