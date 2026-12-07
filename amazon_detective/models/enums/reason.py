from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason(str, Enum):
    """Details the reason the IP address was flagged as suspicious."""

    AWS_THREAT_INTELLIGENCE = "AWS_THREAT_INTELLIGENCE"

    __str__ = str.__str__


ReasonOrStr: TypeAlias = Annotated[Reason | str, open_enum_validator(Reason)]
