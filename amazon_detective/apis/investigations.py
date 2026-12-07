from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_investigation_error import GetInvestigationErrorBody, get_investigation_error_mapper
from ..errors.list_indicators_error import ListIndicatorsErrorBody, list_indicators_error_mapper
from ..errors.list_investigations_error import ListInvestigationsErrorBody, list_investigations_error_mapper
from ..errors.start_investigation_error import StartInvestigationErrorBody, start_investigation_error_mapper
from ..errors.update_investigation_state_error import (
    UpdateInvestigationStateErrorBody,
    update_investigation_state_error_mapper,
)
from ..models.get_investigation_response import GetInvestigationResponse
from ..models.investigations_get_investigation_request import (
    InvestigationsGetInvestigationRequest,
    InvestigationsGetInvestigationRequestDict,
)
from ..models.investigations_list_indicators_request import (
    InvestigationsListIndicatorsRequest,
    InvestigationsListIndicatorsRequestDict,
)
from ..models.investigations_list_investigations_request import (
    InvestigationsListInvestigationsRequest,
    InvestigationsListInvestigationsRequestDict,
)
from ..models.investigations_start_investigation_request import (
    InvestigationsStartInvestigationRequest,
    InvestigationsStartInvestigationRequestDict,
)
from ..models.investigations_update_investigation_state_request import (
    InvestigationsUpdateInvestigationStateRequest,
    InvestigationsUpdateInvestigationStateRequestDict,
)
from ..models.list_indicators_response import ListIndicatorsResponse
from ..models.list_investigations_response import ListInvestigationsResponse
from ..models.start_investigation_response import StartInvestigationResponse
from ..server.server import Server


class Investigations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InvestigationsWithRawResponse(client, server, auth)

    def get_investigation(
        self,
        *,
        body: InvestigationsGetInvestigationRequest | InvestigationsGetInvestigationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetInvestigationResponse:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. GetInvestigation returns the
        investigation results of an investigation for a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyRequestsException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | TooManyRequestsException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_investigation(body=body, request_options=request_options))

    def list_indicators(
        self,
        *,
        body: InvestigationsListIndicatorsRequest | InvestigationsListIndicatorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIndicatorsResponse:
        """Gets the indicators from an investigation. You can use the information from the indicators to determine if an
        IAM user and/or IAM role is involved in an unusual activity that could indicate malicious behavior and its
        impact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyRequestsException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | TooManyRequestsException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_indicators(body=body, request_options=request_options))

    def list_investigations(
        self,
        *,
        body: InvestigationsListInvestigationsRequest | InvestigationsListInvestigationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInvestigationsResponse:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. ListInvestigations lists all
        active Detective investigations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyRequestsException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | TooManyRequestsException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_investigations(body=body, request_options=request_options))

    def start_investigation(
        self,
        *,
        body: InvestigationsStartInvestigationRequest | InvestigationsStartInvestigationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartInvestigationResponse:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. StartInvestigation initiates an
        investigation on an entity in a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyRequestsException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | TooManyRequestsException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_investigation(body=body, request_options=request_options))

    def update_investigation_state(
        self,
        *,
        body: (
            InvestigationsUpdateInvestigationStateRequest | InvestigationsUpdateInvestigationStateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the state of an investigation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyRequestsException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | TooManyRequestsException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_investigation_state(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> InvestigationsWithRawResponse:
        return self._with_raw_response


class AsyncInvestigations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInvestigationsWithRawResponse(client, server, auth)

    async def get_investigation(
        self,
        *,
        body: InvestigationsGetInvestigationRequest | InvestigationsGetInvestigationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetInvestigationResponse:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. GetInvestigation returns the
        investigation results of an investigation for a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyRequestsException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | TooManyRequestsException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_investigation(body=body, request_options=request_options))

    async def list_indicators(
        self,
        *,
        body: InvestigationsListIndicatorsRequest | InvestigationsListIndicatorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIndicatorsResponse:
        """Gets the indicators from an investigation. You can use the information from the indicators to determine if an
        IAM user and/or IAM role is involved in an unusual activity that could indicate malicious behavior and its
        impact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyRequestsException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | TooManyRequestsException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_indicators(body=body, request_options=request_options))

    async def list_investigations(
        self,
        *,
        body: InvestigationsListInvestigationsRequest | InvestigationsListInvestigationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInvestigationsResponse:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. ListInvestigations lists all
        active Detective investigations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyRequestsException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | TooManyRequestsException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_investigations(body=body, request_options=request_options))

    async def start_investigation(
        self,
        *,
        body: InvestigationsStartInvestigationRequest | InvestigationsStartInvestigationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartInvestigationResponse:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. StartInvestigation initiates an
        investigation on an entity in a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyRequestsException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | TooManyRequestsException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_investigation(body=body, request_options=request_options))

    async def update_investigation_state(
        self,
        *,
        body: (
            InvestigationsUpdateInvestigationStateRequest | InvestigationsUpdateInvestigationStateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the state of an investigation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyRequestsException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | TooManyRequestsException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_investigation_state(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncInvestigationsWithRawResponse:
        return self._with_raw_response


class InvestigationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_investigation(
        self,
        *,
        body: InvestigationsGetInvestigationRequest | InvestigationsGetInvestigationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetInvestigationResponse, GetInvestigationErrorBody]:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. GetInvestigation returns the
        investigation results of an investigation for a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/investigations/getInvestigation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvestigationsGetInvestigationRequest | InvestigationsGetInvestigationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInvestigationResponse],
            error_mapper=get_investigation_error_mapper,
            request_options=request_options,
        )

    def list_indicators(
        self,
        *,
        body: InvestigationsListIndicatorsRequest | InvestigationsListIndicatorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIndicatorsResponse, ListIndicatorsErrorBody]:
        """Gets the indicators from an investigation. You can use the information from the indicators to determine if an
        IAM user and/or IAM role is involved in an unusual activity that could indicate malicious behavior and its
        impact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/investigations/listIndicators"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvestigationsListIndicatorsRequest | InvestigationsListIndicatorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIndicatorsResponse],
            error_mapper=list_indicators_error_mapper,
            request_options=request_options,
        )

    def list_investigations(
        self,
        *,
        body: InvestigationsListInvestigationsRequest | InvestigationsListInvestigationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvestigationsResponse, ListInvestigationsErrorBody]:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. ListInvestigations lists all
        active Detective investigations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/investigations/listInvestigations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InvestigationsListInvestigationsRequest | InvestigationsListInvestigationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInvestigationsResponse],
            error_mapper=list_investigations_error_mapper,
            request_options=request_options,
        )

    def start_investigation(
        self,
        *,
        body: InvestigationsStartInvestigationRequest | InvestigationsStartInvestigationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartInvestigationResponse, StartInvestigationErrorBody]:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. StartInvestigation initiates an
        investigation on an entity in a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/investigations/startInvestigation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InvestigationsStartInvestigationRequest | InvestigationsStartInvestigationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartInvestigationResponse],
            error_mapper=start_investigation_error_mapper,
            request_options=request_options,
        )

    def update_investigation_state(
        self,
        *,
        body: (
            InvestigationsUpdateInvestigationStateRequest | InvestigationsUpdateInvestigationStateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateInvestigationStateErrorBody]:
        """Updates the state of an investigation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/investigations/updateInvestigationState"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InvestigationsUpdateInvestigationStateRequest | InvestigationsUpdateInvestigationStateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_investigation_state_error_mapper,
            request_options=request_options,
        )


class AsyncInvestigationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_investigation(
        self,
        *,
        body: InvestigationsGetInvestigationRequest | InvestigationsGetInvestigationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetInvestigationResponse, GetInvestigationErrorBody]:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. GetInvestigation returns the
        investigation results of an investigation for a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/investigations/getInvestigation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvestigationsGetInvestigationRequest | InvestigationsGetInvestigationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInvestigationResponse],
            error_mapper=get_investigation_error_mapper,
            request_options=request_options,
        )

    async def list_indicators(
        self,
        *,
        body: InvestigationsListIndicatorsRequest | InvestigationsListIndicatorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIndicatorsResponse, ListIndicatorsErrorBody]:
        """Gets the indicators from an investigation. You can use the information from the indicators to determine if an
        IAM user and/or IAM role is involved in an unusual activity that could indicate malicious behavior and its
        impact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/investigations/listIndicators"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvestigationsListIndicatorsRequest | InvestigationsListIndicatorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIndicatorsResponse],
            error_mapper=list_indicators_error_mapper,
            request_options=request_options,
        )

    async def list_investigations(
        self,
        *,
        body: InvestigationsListInvestigationsRequest | InvestigationsListInvestigationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvestigationsResponse, ListInvestigationsErrorBody]:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. ListInvestigations lists all
        active Detective investigations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/investigations/listInvestigations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InvestigationsListInvestigationsRequest | InvestigationsListInvestigationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInvestigationsResponse],
            error_mapper=list_investigations_error_mapper,
            request_options=request_options,
        )

    async def start_investigation(
        self,
        *,
        body: InvestigationsStartInvestigationRequest | InvestigationsStartInvestigationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartInvestigationResponse, StartInvestigationErrorBody]:
        """Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An
        indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with
        a high level of confidence) identify malicious activity or a security incident. StartInvestigation initiates an
        investigation on an entity in a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/investigations/startInvestigation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InvestigationsStartInvestigationRequest | InvestigationsStartInvestigationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartInvestigationResponse],
            error_mapper=start_investigation_error_mapper,
            request_options=request_options,
        )

    async def update_investigation_state(
        self,
        *,
        body: (
            InvestigationsUpdateInvestigationStateRequest | InvestigationsUpdateInvestigationStateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateInvestigationStateErrorBody]:
        """Updates the state of an investigation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/investigations/updateInvestigationState"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InvestigationsUpdateInvestigationStateRequest | InvestigationsUpdateInvestigationStateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_investigation_state_error_mapper,
            request_options=request_options,
        )
