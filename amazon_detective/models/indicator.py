from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.indicator_type import IndicatorTypeOrStr
from .indicator_detail import IndicatorDetail, IndicatorDetailDict


class Indicator(SdkBaseModel):
    indicator_type: Optional[IndicatorTypeOrStr] = Field(default=UNSET, alias="IndicatorType")
    """The type of indicator."""

    indicator_detail: Optional[IndicatorDetail] = Field(default=UNSET, alias="IndicatorDetail")


class IndicatorDict(TypedDict):
    indicator_type: NotRequired[IndicatorTypeOrStr]
    indicator_detail: NotRequired[IndicatorDetailDict]
