from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatasourcePackageIngestState(str, Enum):
    """Details on which data source packages are ingested for a member account."""

    STARTED = "STARTED"
    STOPPED = "STOPPED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DatasourcePackageIngestStateOrStr: TypeAlias = Annotated[
    DatasourcePackageIngestState | str, open_enum_validator(DatasourcePackageIngestState)
]
