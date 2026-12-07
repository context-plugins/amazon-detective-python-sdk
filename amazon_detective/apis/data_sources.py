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
from ..errors.batch_get_graph_member_datasources_error import (
    BatchGetGraphMemberDatasourcesErrorBody,
    batch_get_graph_member_datasources_error_mapper,
)
from ..errors.batch_get_membership_datasources_error import (
    BatchGetMembershipDatasourcesErrorBody,
    batch_get_membership_datasources_error_mapper,
)
from ..errors.list_datasource_packages_error import (
    ListDatasourcePackagesErrorBody,
    list_datasource_packages_error_mapper,
)
from ..errors.update_datasource_packages_error import (
    UpdateDatasourcePackagesErrorBody,
    update_datasource_packages_error_mapper,
)
from ..models.batch_get_graph_member_datasources_response import BatchGetGraphMemberDatasourcesResponse
from ..models.batch_get_membership_datasources_response import BatchGetMembershipDatasourcesResponse
from ..models.graph_datasources_get_request import GraphDatasourcesGetRequest, GraphDatasourcesGetRequestDict
from ..models.graph_datasources_list_request import GraphDatasourcesListRequest, GraphDatasourcesListRequestDict
from ..models.graph_datasources_update_request import GraphDatasourcesUpdateRequest, GraphDatasourcesUpdateRequestDict
from ..models.list_datasource_packages_response import ListDatasourcePackagesResponse
from ..models.membership_datasources_get_request import (
    MembershipDatasourcesGetRequest,
    MembershipDatasourcesGetRequestDict,
)
from ..server.server import Server


class DataSources:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataSourcesWithRawResponse(client, server, auth)

    def batch_get_graph_member_datasources(
        self,
        *,
        body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetGraphMemberDatasourcesResponse:
        """Gets data source package information for the behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_graph_member_datasources(body=body, request_options=request_options)
        )

    def batch_get_membership_datasources(
        self,
        *,
        body: MembershipDatasourcesGetRequest | MembershipDatasourcesGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetMembershipDatasourcesResponse:
        """Gets information on the data source package history for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_membership_datasources(body=body, request_options=request_options)
        )

    def list_datasource_packages(
        self,
        *,
        body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDatasourcePackagesResponse:
        """Lists data source packages in the behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_datasource_packages(body=body, request_options=request_options))

    def update_datasource_packages(
        self,
        *,
        body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Starts a data source package for the Detective behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_datasource_packages(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DataSourcesWithRawResponse:
        return self._with_raw_response


class AsyncDataSources:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataSourcesWithRawResponse(client, server, auth)

    async def batch_get_graph_member_datasources(
        self,
        *,
        body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetGraphMemberDatasourcesResponse:
        """Gets data source package information for the behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_graph_member_datasources(body=body, request_options=request_options)
        )

    async def batch_get_membership_datasources(
        self,
        *,
        body: MembershipDatasourcesGetRequest | MembershipDatasourcesGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetMembershipDatasourcesResponse:
        """Gets information on the data source package history for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_membership_datasources(body=body, request_options=request_options)
        )

    async def list_datasource_packages(
        self,
        *,
        body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDatasourcePackagesResponse:
        """Lists data source packages in the behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_datasource_packages(body=body, request_options=request_options)
        )

    async def update_datasource_packages(
        self,
        *,
        body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Starts a data source package for the Detective behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_datasource_packages(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDataSourcesWithRawResponse:
        return self._with_raw_response


class DataSourcesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_graph_member_datasources(
        self,
        *,
        body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetGraphMemberDatasourcesResponse, BatchGetGraphMemberDatasourcesErrorBody]:
        """Gets data source package information for the behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/datasources/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetGraphMemberDatasourcesResponse],
            error_mapper=batch_get_graph_member_datasources_error_mapper,
            request_options=request_options,
        )

    def batch_get_membership_datasources(
        self,
        *,
        body: MembershipDatasourcesGetRequest | MembershipDatasourcesGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetMembershipDatasourcesResponse, BatchGetMembershipDatasourcesErrorBody]:
        """Gets information on the data source package history for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/membership/datasources/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipDatasourcesGetRequest | MembershipDatasourcesGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetMembershipDatasourcesResponse],
            error_mapper=batch_get_membership_datasources_error_mapper,
            request_options=request_options,
        )

    def list_datasource_packages(
        self,
        *,
        body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasourcePackagesResponse, ListDatasourcePackagesErrorBody]:
        """Lists data source packages in the behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/datasources/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDatasourcePackagesResponse],
            error_mapper=list_datasource_packages_error_mapper,
            request_options=request_options,
        )

    def update_datasource_packages(
        self,
        *,
        body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateDatasourcePackagesErrorBody]:
        """Starts a data source package for the Detective behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/datasources/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_datasource_packages_error_mapper,
            request_options=request_options,
        )


class AsyncDataSourcesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_graph_member_datasources(
        self,
        *,
        body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetGraphMemberDatasourcesResponse, BatchGetGraphMemberDatasourcesErrorBody]:
        """Gets data source package information for the behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/datasources/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetGraphMemberDatasourcesResponse],
            error_mapper=batch_get_graph_member_datasources_error_mapper,
            request_options=request_options,
        )

    async def batch_get_membership_datasources(
        self,
        *,
        body: MembershipDatasourcesGetRequest | MembershipDatasourcesGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetMembershipDatasourcesResponse, BatchGetMembershipDatasourcesErrorBody]:
        """Gets information on the data source package history for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/membership/datasources/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipDatasourcesGetRequest | MembershipDatasourcesGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetMembershipDatasourcesResponse],
            error_mapper=batch_get_membership_datasources_error_mapper,
            request_options=request_options,
        )

    async def list_datasource_packages(
        self,
        *,
        body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasourcePackagesResponse, ListDatasourcePackagesErrorBody]:
        """Lists data source packages in the behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/datasources/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDatasourcePackagesResponse],
            error_mapper=list_datasource_packages_error_mapper,
            request_options=request_options,
        )

    async def update_datasource_packages(
        self,
        *,
        body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateDatasourcePackagesErrorBody]:
        """Starts a data source package for the Detective behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/datasources/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_datasource_packages_error_mapper,
            request_options=request_options,
        )
