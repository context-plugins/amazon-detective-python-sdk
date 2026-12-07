from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.field_model import FieldModelOrStr
from .enums.sort_order import SortOrderOrStr


class SortCriteria(SdkBaseModel):
    field: Optional[FieldModelOrStr] = Field(default=UNSET, alias="Field")
    """Represents the Field attribute to sort investigations."""

    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="SortOrder")
    """The order by which the sorted findings are displayed."""


class SortCriteriaDict(TypedDict):
    field: NotRequired[FieldModelOrStr]
    sort_order: NotRequired[SortOrderOrStr]
