from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.too_many_requests_exception import TooManyRequestsException
from ..models.validation_exception import ValidationException

DescribeOrganizationConfigurationErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | TooManyRequestsException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeOrganizationConfigurationError:
    def map(self, status_code: int, content: bytes) -> DescribeOrganizationConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


describe_organization_configuration_error_mapper: Final[
    ErrorMapper[DescribeOrganizationConfigurationErrorBody]
] = _DescribeOrganizationConfigurationError()
