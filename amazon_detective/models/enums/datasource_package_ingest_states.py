from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatasourcePackageIngestStates(str, Enum):
    STARTED = "STARTED"
    STOPPED = "STOPPED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DatasourcePackageIngestStatesOrStr: TypeAlias = Annotated[
    DatasourcePackageIngestStates | str, open_enum_validator(DatasourcePackageIngestStates)
]
