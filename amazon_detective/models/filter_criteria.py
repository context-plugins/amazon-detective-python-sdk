from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_filter import DateFilter, DateFilterDict
from .string_filter import StringFilter, StringFilterDict


class FilterCriteria(SdkBaseModel):
    severity: Optional[StringFilter] = Field(default=UNSET, alias="Severity")
    status: Optional[StringFilter] = Field(default=UNSET, alias="Status")
    state: Optional[StringFilter] = Field(default=UNSET, alias="State")
    entity_arn: Optional[StringFilter] = Field(default=UNSET, alias="EntityArn")
    created_time: Optional[DateFilter] = Field(default=UNSET, alias="CreatedTime")


class FilterCriteriaDict(TypedDict):
    severity: NotRequired[StringFilterDict]
    status: NotRequired[StringFilterDict]
    state: NotRequired[StringFilterDict]
    entity_arn: NotRequired[StringFilterDict]
    created_time: NotRequired[DateFilterDict]
