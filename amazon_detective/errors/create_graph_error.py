from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException

CreateGraphErrorBody: TypeAlias = (
    ServiceQuotaExceededException | AccessDeniedException | ConflictException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateGraphError:
    def map(self, status_code: int, content: bytes) -> CreateGraphErrorBody:
        match status_code:
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


create_graph_error_mapper: Final[ErrorMapper[CreateGraphErrorBody]] = _CreateGraphError()
