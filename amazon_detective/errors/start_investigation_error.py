from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.too_many_requests_exception import TooManyRequestsException
from ..models.validation_exception import ValidationException

StartInvestigationErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | ResourceNotFoundException
    | TooManyRequestsException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StartInvestigationError:
    def map(self, status_code: int, content: bytes) -> StartInvestigationErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


start_investigation_error_mapper: Final[ErrorMapper[StartInvestigationErrorBody]] = _StartInvestigationError()
