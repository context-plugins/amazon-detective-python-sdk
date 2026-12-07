from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeverityInvestigationDetail(str, Enum):
    """Severity based on the likelihood and impact of the indicators of compromise discovered in the investigation."""

    INFORMATIONAL = "INFORMATIONAL"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

    __str__ = str.__str__


SeverityInvestigationDetailOrStr: TypeAlias = Annotated[
    SeverityInvestigationDetail | str, open_enum_validator(SeverityInvestigationDetail)
]
