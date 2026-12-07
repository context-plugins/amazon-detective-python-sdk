from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatasourcePackage(str, Enum):
    DETECTIVE_CORE = "DETECTIVE_CORE"
    EKS_AUDIT = "EKS_AUDIT"
    ASFF_SECURITYHUB_FINDING = "ASFF_SECURITYHUB_FINDING"

    __str__ = str.__str__


DatasourcePackageOrStr: TypeAlias = Annotated[DatasourcePackage | str, open_enum_validator(DatasourcePackage)]
