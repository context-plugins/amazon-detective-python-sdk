from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OrgsDescribeOrganizationConfigurationRequest(SdkBaseModel):
    graph_arn: str = Field(alias="GraphArn")
    """The ARN of the organization behavior graph."""


class OrgsDescribeOrganizationConfigurationRequestDict(TypedDict):
    graph_arn: str
