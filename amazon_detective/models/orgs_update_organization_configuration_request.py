from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrgsUpdateOrganizationConfigurationRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the organization behavior graph."""

    auto_enable: Optional[bool] = Field(default=UNSET, alias="AutoEnable")
    """Indicates whether to automatically enable new organization accounts as member accounts in the organization
    behavior graph."""


class OrgsUpdateOrganizationConfigurationRequestDict(TypedDict):
    graph_arn: str
    auto_enable: NotRequired[bool]
