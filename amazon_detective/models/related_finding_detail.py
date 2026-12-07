from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelatedFindingDetail(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the related finding."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of finding."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address of the finding."""


class RelatedFindingDetailDict(TypedDict):
    arn: NotRequired[str]
    type_: NotRequired[str]
    ip_address: NotRequired[str]
