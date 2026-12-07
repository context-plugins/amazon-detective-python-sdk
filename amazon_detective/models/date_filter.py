from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class DateFilter(SdkBaseModel):
    start_inclusive: RFC3339DateTime = Field(alias="StartInclusive")
    """A timestamp representing the start of the time period from when data is filtered, including the start date."""

    end_inclusive: RFC3339DateTime = Field(alias="EndInclusive")
    """A timestamp representing the end date of the time period until when data is filtered, including the end date."""


class DateFilterDict(TypedDict):
    start_inclusive: RFC3339DateTime
    end_inclusive: RFC3339DateTime
