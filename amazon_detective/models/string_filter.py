from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StringFilter(SdkBaseModel):
    value: str = Field(alias="Value")
    """The string filter value."""


class StringFilterDict(TypedDict):
    value: str
