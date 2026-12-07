from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndicatorType(str, Enum):
    """The type of indicator."""

    TTP_OBSERVED = "TTP_OBSERVED"
    IMPOSSIBLE_TRAVEL = "IMPOSSIBLE_TRAVEL"
    FLAGGED_IP_ADDRESS = "FLAGGED_IP_ADDRESS"
    NEW_GEOLOCATION = "NEW_GEOLOCATION"
    NEW_ASO = "NEW_ASO"
    NEW_USER_AGENT = "NEW_USER_AGENT"
    RELATED_FINDING = "RELATED_FINDING"
    RELATED_FINDING_GROUP = "RELATED_FINDING_GROUP"

    __str__ = str.__str__


IndicatorTypeOrStr: TypeAlias = Annotated[IndicatorType | str, open_enum_validator(IndicatorType)]
