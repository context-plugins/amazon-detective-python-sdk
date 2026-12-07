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
from ..errors.batch_get_graph_member_datasources2_error import (
    BatchGetGraphMemberDatasources2ErrorBody,
    batch_get_graph_member_datasources2_error_mapper,
)
from ..errors.create_graph_error import CreateGraphErrorBody, create_graph_error_mapper
from ..errors.create_members_error import CreateMembersErrorBody, create_members_error_mapper
from ..errors.delete_graph_error import DeleteGraphErrorBody, delete_graph_error_mapper
from ..errors.delete_members_error import DeleteMembersErrorBody, delete_members_error_mapper
from ..errors.get_members_error import GetMembersErrorBody, get_members_error_mapper
from ..errors.list_datasource_packages2_error import (
    ListDatasourcePackages2ErrorBody,
    list_datasource_packages2_error_mapper,
)
from ..errors.list_graphs_error import ListGraphsErrorBody, list_graphs_error_mapper
from ..errors.list_members_error import ListMembersErrorBody, list_members_error_mapper
from ..errors.start_monitoring_member_error import StartMonitoringMemberErrorBody, start_monitoring_member_error_mapper
from ..errors.update_datasource_packages2_error import (
    UpdateDatasourcePackages2ErrorBody,
    update_datasource_packages2_error_mapper,
)
from ..models.batch_get_graph_member_datasources_response import BatchGetGraphMemberDatasourcesResponse
from ..models.create_graph_response import CreateGraphResponse
from ..models.create_members_response import CreateMembersResponse
from ..models.delete_members_response import DeleteMembersResponse
from ..models.get_members_response import GetMembersResponse
from ..models.graph_datasources_get_request import GraphDatasourcesGetRequest, GraphDatasourcesGetRequestDict
from ..models.graph_datasources_list_request import GraphDatasourcesListRequest, GraphDatasourcesListRequestDict
from ..models.graph_datasources_update_request import GraphDatasourcesUpdateRequest, GraphDatasourcesUpdateRequestDict
from ..models.graph_member_monitoringstate_request import (
    GraphMemberMonitoringstateRequest,
    GraphMemberMonitoringstateRequestDict,
)
from ..models.graph_members_get_request import GraphMembersGetRequest, GraphMembersGetRequestDict
from ..models.graph_members_list_request import GraphMembersListRequest, GraphMembersListRequestDict
from ..models.graph_members_removal_request import GraphMembersRemovalRequest, GraphMembersRemovalRequestDict
from ..models.graph_members_request import GraphMembersRequest, GraphMembersRequestDict
from ..models.graph_removal_request import GraphRemovalRequest, GraphRemovalRequestDict
from ..models.graph_request import GraphRequest, GraphRequestDict
from ..models.graphs_list_request import GraphsListRequest, GraphsListRequestDict
from ..models.list_datasource_packages_response import ListDatasourcePackagesResponse
from ..models.list_graphs_response import ListGraphsResponse
from ..models.list_members_response import ListMembersResponse
from ..server.server import Server


class GraphApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GraphApiWithRawResponse(client, server, auth)

    def batch_get_graph_member_datasources2(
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
            self._with_raw_response.batch_get_graph_member_datasources2(body=body, request_options=request_options)
        )

    def create_graph(
        self,
        *,
        body: GraphRequest | GraphRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGraphResponse:
        """Creates a new behavior graph for the calling account, and sets that account as the administrator account.
        This operation is called by the account that is enabling Detective. The operation also enables Detective for the
        calling account in the currently selected Region. It returns the ARN of the new behavior graph. CreateGraph
        triggers a process to create the corresponding data tables for the new behavior graph. An account can only be
        the administrator account for one behavior graph within a Region. If the same account calls CreateGraph with the
        same administrator account, it always returns the same behavior graph ARN. It does not create a new behavior
        graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ``error`` is ``ServiceQuotaExceededException | AccessDeniedException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_graph(body=body, request_options=request_options))

    def create_members(
        self,
        *,
        body: GraphMembersRequest | GraphMembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMembersResponse:
        """CreateMembers is used to send invitations to accounts. For the organization behavior graph, the Detective
        administrator account uses CreateMembers to enable organization accounts as member accounts. For invited
        accounts, CreateMembers sends a request to invite the specified Amazon Web Services accounts to be member
        accounts in the behavior graph. This operation can only be called by the administrator account for a behavior
        graph. CreateMembers verifies the accounts and then invites the verified accounts. The administrator can
        optionally specify to not send invitation emails to the member accounts. This would be used when the
        administrator manages their member accounts centrally. For organization accounts in the organization behavior
        graph, CreateMembers attempts to enable the accounts. The organization accounts do not receive invitations. The
        request provides the behavior graph ARN and the list of accounts to invite or to enable. The response separates
        the requested accounts into two lists: The accounts that CreateMembers was able to process. For invited
        accounts, includes member accounts that are being verified, that have passed verification and are to be invited,
        and that have fa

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
        return unwrap(self._with_raw_response.create_members(body=body, request_options=request_options))

    def delete_graph(
        self,
        *,
        body: GraphRemovalRequest | GraphRemovalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Disables the specified behavior graph and queues it to be deleted. This operation removes the behavior graph
        from each member account's list of behavior graphs. DeleteGraph can only be called by the administrator account
        for a behavior graph.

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
        return unwrap(self._with_raw_response.delete_graph(body=body, request_options=request_options))

    def delete_members(
        self,
        *,
        body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteMembersResponse:
        """Removes the specified member accounts from the behavior graph. The removed accounts no longer contribute data
        to the behavior graph. This operation can only be called by the administrator account for the behavior graph.
        For invited accounts, the removed accounts are deleted from the list of accounts in the behavior graph. To
        restore the account, the administrator account must send another invitation. For organization accounts in the
        organization behavior graph, the Detective administrator account can always enable the organization account
        again. Organization accounts that are not enabled as member accounts are not included in the ListMembers results
        for the organization behavior graph. An administrator account cannot use DeleteMembers to remove their own
        account from the behavior graph. To disable a behavior graph, the administrator account uses the DeleteGraph API
        method.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_members(body=body, request_options=request_options))

    def get_members(
        self,
        *,
        body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMembersResponse:
        """Returns the membership details for specified member accounts for a behavior graph.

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
        return unwrap(self._with_raw_response.get_members(body=body, request_options=request_options))

    def list_datasource_packages2(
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
        return unwrap(self._with_raw_response.list_datasource_packages2(body=body, request_options=request_options))

    def list_graphs(
        self,
        *,
        body: GraphsListRequest | GraphsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGraphsResponse:
        """Returns the list of behavior graphs that the calling account is an administrator account of. This operation
        can only be called by an administrator account. Because an account can currently only be the administrator of
        one behavior graph within a Region, the results always contain a single behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_graphs(body=body, request_options=request_options))

    def list_members(
        self,
        *,
        body: GraphMembersListRequest | GraphMembersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMembersResponse:
        """Retrieves the list of member accounts for a behavior graph. For invited accounts, the results do not include
        member accounts that were removed from the behavior graph. For the organization behavior graph, the results do
        not include organization accounts that the Detective administrator account has not enabled as member accounts.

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
        return unwrap(self._with_raw_response.list_members(body=body, request_options=request_options))

    def start_monitoring_member(
        self,
        *,
        body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Sends a request to enable data ingest for a member account that has a status of ACCEPTED_BUT_DISABLED. For
        valid member accounts, the status is updated as follows. If Detective enabled the member account, then the new
        status is ENABLED. If Detective cannot enable the member account, the status remains ACCEPTED_BUT_DISABLED.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_monitoring_member(body=body, request_options=request_options))

    def update_datasource_packages2(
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
        return unwrap(self._with_raw_response.update_datasource_packages2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> GraphApiWithRawResponse:
        return self._with_raw_response


class AsyncGraphApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGraphApiWithRawResponse(client, server, auth)

    async def batch_get_graph_member_datasources2(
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
            await self._with_raw_response.batch_get_graph_member_datasources2(
                body=body, request_options=request_options
            ),
        )

    async def create_graph(
        self,
        *,
        body: GraphRequest | GraphRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGraphResponse:
        """Creates a new behavior graph for the calling account, and sets that account as the administrator account.
        This operation is called by the account that is enabling Detective. The operation also enables Detective for the
        calling account in the currently selected Region. It returns the ARN of the new behavior graph. CreateGraph
        triggers a process to create the corresponding data tables for the new behavior graph. An account can only be
        the administrator account for one behavior graph within a Region. If the same account calls CreateGraph with the
        same administrator account, it always returns the same behavior graph ARN. It does not create a new behavior
        graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ``error`` is ``ServiceQuotaExceededException | AccessDeniedException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_graph(body=body, request_options=request_options))

    async def create_members(
        self,
        *,
        body: GraphMembersRequest | GraphMembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMembersResponse:
        """CreateMembers is used to send invitations to accounts. For the organization behavior graph, the Detective
        administrator account uses CreateMembers to enable organization accounts as member accounts. For invited
        accounts, CreateMembers sends a request to invite the specified Amazon Web Services accounts to be member
        accounts in the behavior graph. This operation can only be called by the administrator account for a behavior
        graph. CreateMembers verifies the accounts and then invites the verified accounts. The administrator can
        optionally specify to not send invitation emails to the member accounts. This would be used when the
        administrator manages their member accounts centrally. For organization accounts in the organization behavior
        graph, CreateMembers attempts to enable the accounts. The organization accounts do not receive invitations. The
        request provides the behavior graph ARN and the list of accounts to invite or to enable. The response separates
        the requested accounts into two lists: The accounts that CreateMembers was able to process. For invited
        accounts, includes member accounts that are being verified, that have passed verification and are to be invited,
        and that have fa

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
        return unwrap(await self._with_raw_response.create_members(body=body, request_options=request_options))

    async def delete_graph(
        self,
        *,
        body: GraphRemovalRequest | GraphRemovalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Disables the specified behavior graph and queues it to be deleted. This operation removes the behavior graph
        from each member account's list of behavior graphs. DeleteGraph can only be called by the administrator account
        for a behavior graph.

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
        return unwrap(await self._with_raw_response.delete_graph(body=body, request_options=request_options))

    async def delete_members(
        self,
        *,
        body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteMembersResponse:
        """Removes the specified member accounts from the behavior graph. The removed accounts no longer contribute data
        to the behavior graph. This operation can only be called by the administrator account for the behavior graph.
        For invited accounts, the removed accounts are deleted from the list of accounts in the behavior graph. To
        restore the account, the administrator account must send another invitation. For organization accounts in the
        organization behavior graph, the Detective administrator account can always enable the organization account
        again. Organization accounts that are not enabled as member accounts are not included in the ListMembers results
        for the organization behavior graph. An administrator account cannot use DeleteMembers to remove their own
        account from the behavior graph. To disable a behavior graph, the administrator account uses the DeleteGraph API
        method.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_members(body=body, request_options=request_options))

    async def get_members(
        self,
        *,
        body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMembersResponse:
        """Returns the membership details for specified member accounts for a behavior graph.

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
        return unwrap(await self._with_raw_response.get_members(body=body, request_options=request_options))

    async def list_datasource_packages2(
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
            await self._with_raw_response.list_datasource_packages2(body=body, request_options=request_options)
        )

    async def list_graphs(
        self,
        *,
        body: GraphsListRequest | GraphsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGraphsResponse:
        """Returns the list of behavior graphs that the calling account is an administrator account of. This operation
        can only be called by an administrator account. Because an account can currently only be the administrator of
        one behavior graph within a Region, the results always contain a single behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_graphs(body=body, request_options=request_options))

    async def list_members(
        self,
        *,
        body: GraphMembersListRequest | GraphMembersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMembersResponse:
        """Retrieves the list of member accounts for a behavior graph. For invited accounts, the results do not include
        member accounts that were removed from the behavior graph. For the organization behavior graph, the results do
        not include organization accounts that the Detective administrator account has not enabled as member accounts.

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
        return unwrap(await self._with_raw_response.list_members(body=body, request_options=request_options))

    async def start_monitoring_member(
        self,
        *,
        body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Sends a request to enable data ingest for a member account that has a status of ACCEPTED_BUT_DISABLED. For
        valid member accounts, the status is updated as follows. If Detective enabled the member account, then the new
        status is ENABLED. If Detective cannot enable the member account, the status remains ACCEPTED_BUT_DISABLED.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_monitoring_member(body=body, request_options=request_options))

    async def update_datasource_packages2(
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
            await self._with_raw_response.update_datasource_packages2(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGraphApiWithRawResponse:
        return self._with_raw_response


class GraphApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_graph_member_datasources2(
        self,
        *,
        body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetGraphMemberDatasourcesResponse, BatchGetGraphMemberDatasources2ErrorBody]:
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
            error_mapper=batch_get_graph_member_datasources2_error_mapper,
            request_options=request_options,
        )

    def create_graph(
        self,
        *,
        body: GraphRequest | GraphRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGraphResponse, CreateGraphErrorBody]:
        """Creates a new behavior graph for the calling account, and sets that account as the administrator account.
        This operation is called by the account that is enabling Detective. The operation also enables Detective for the
        calling account in the currently selected Region. It returns the ARN of the new behavior graph. CreateGraph
        triggers a process to create the corresponding data tables for the new behavior graph. An account can only be
        the administrator account for one behavior graph within a Region. If the same account calls CreateGraph with the
        same administrator account, it always returns the same behavior graph ARN. It does not create a new behavior
        graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphRequest | GraphRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGraphResponse],
            error_mapper=create_graph_error_mapper,
            request_options=request_options,
        )

    def create_members(
        self,
        *,
        body: GraphMembersRequest | GraphMembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMembersResponse, CreateMembersErrorBody]:
        """CreateMembers is used to send invitations to accounts. For the organization behavior graph, the Detective
        administrator account uses CreateMembers to enable organization accounts as member accounts. For invited
        accounts, CreateMembers sends a request to invite the specified Amazon Web Services accounts to be member
        accounts in the behavior graph. This operation can only be called by the administrator account for a behavior
        graph. CreateMembers verifies the accounts and then invites the verified accounts. The administrator can
        optionally specify to not send invitation emails to the member accounts. This would be used when the
        administrator manages their member accounts centrally. For organization accounts in the organization behavior
        graph, CreateMembers attempts to enable the accounts. The organization accounts do not receive invitations. The
        request provides the behavior graph ARN and the list of accounts to invite or to enable. The response separates
        the requested accounts into two lists: The accounts that CreateMembers was able to process. For invited
        accounts, includes member accounts that are being verified, that have passed verification and are to be invited,
        and that have fa

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/members"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphMembersRequest | GraphMembersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMembersResponse],
            error_mapper=create_members_error_mapper,
            request_options=request_options,
        )

    def delete_graph(
        self,
        *,
        body: GraphRemovalRequest | GraphRemovalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteGraphErrorBody]:
        """Disables the specified behavior graph and queues it to be deleted. This operation removes the behavior graph
        from each member account's list of behavior graphs. DeleteGraph can only be called by the administrator account
        for a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphRemovalRequest | GraphRemovalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_graph_error_mapper,
            request_options=request_options,
        )

    def delete_members(
        self,
        *,
        body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMembersResponse, DeleteMembersErrorBody]:
        """Removes the specified member accounts from the behavior graph. The removed accounts no longer contribute data
        to the behavior graph. This operation can only be called by the administrator account for the behavior graph.
        For invited accounts, the removed accounts are deleted from the list of accounts in the behavior graph. To
        restore the account, the administrator account must send another invitation. For organization accounts in the
        organization behavior graph, the Detective administrator account can always enable the organization account
        again. Organization accounts that are not enabled as member accounts are not included in the ListMembers results
        for the organization behavior graph. An administrator account cannot use DeleteMembers to remove their own
        account from the behavior graph. To disable a behavior graph, the administrator account uses the DeleteGraph API
        method.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/members/removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteMembersResponse],
            error_mapper=delete_members_error_mapper,
            request_options=request_options,
        )

    def get_members(
        self,
        *,
        body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMembersResponse, GetMembersErrorBody]:
        """Returns the membership details for specified member accounts for a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/members/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphMembersGetRequest | GraphMembersGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMembersResponse],
            error_mapper=get_members_error_mapper,
            request_options=request_options,
        )

    def list_datasource_packages2(
        self,
        *,
        body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasourcePackagesResponse, ListDatasourcePackages2ErrorBody]:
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
            error_mapper=list_datasource_packages2_error_mapper,
            request_options=request_options,
        )

    def list_graphs(
        self,
        *,
        body: GraphsListRequest | GraphsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGraphsResponse, ListGraphsErrorBody]:
        """Returns the list of behavior graphs that the calling account is an administrator account of. This operation
        can only be called by an administrator account. Because an account can currently only be the administrator of
        one behavior graph within a Region, the results always contain a single behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graphs/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphsListRequest | GraphsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGraphsResponse],
            error_mapper=list_graphs_error_mapper,
            request_options=request_options,
        )

    def list_members(
        self,
        *,
        body: GraphMembersListRequest | GraphMembersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembersErrorBody]:
        """Retrieves the list of member accounts for a behavior graph. For invited accounts, the results do not include
        member accounts that were removed from the behavior graph. For the organization behavior graph, the results do
        not include organization accounts that the Detective administrator account has not enabled as member accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/members/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphMembersListRequest | GraphMembersListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMembersResponse],
            error_mapper=list_members_error_mapper,
            request_options=request_options,
        )

    def start_monitoring_member(
        self,
        *,
        body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, StartMonitoringMemberErrorBody]:
        """Sends a request to enable data ingest for a member account that has a status of ACCEPTED_BUT_DISABLED. For
        valid member accounts, the status is updated as follows. If Detective enabled the member account, then the new
        status is ENABLED. If Detective cannot enable the member account, the status remains ACCEPTED_BUT_DISABLED.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/member/monitoringstate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=start_monitoring_member_error_mapper,
            request_options=request_options,
        )

    def update_datasource_packages2(
        self,
        *,
        body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateDatasourcePackages2ErrorBody]:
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
            error_mapper=update_datasource_packages2_error_mapper,
            request_options=request_options,
        )


class AsyncGraphApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_graph_member_datasources2(
        self,
        *,
        body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetGraphMemberDatasourcesResponse, BatchGetGraphMemberDatasources2ErrorBody]:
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
            error_mapper=batch_get_graph_member_datasources2_error_mapper,
            request_options=request_options,
        )

    async def create_graph(
        self,
        *,
        body: GraphRequest | GraphRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGraphResponse, CreateGraphErrorBody]:
        """Creates a new behavior graph for the calling account, and sets that account as the administrator account.
        This operation is called by the account that is enabling Detective. The operation also enables Detective for the
        calling account in the currently selected Region. It returns the ARN of the new behavior graph. CreateGraph
        triggers a process to create the corresponding data tables for the new behavior graph. An account can only be
        the administrator account for one behavior graph within a Region. If the same account calls CreateGraph with the
        same administrator account, it always returns the same behavior graph ARN. It does not create a new behavior
        graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphRequest | GraphRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGraphResponse],
            error_mapper=create_graph_error_mapper,
            request_options=request_options,
        )

    async def create_members(
        self,
        *,
        body: GraphMembersRequest | GraphMembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMembersResponse, CreateMembersErrorBody]:
        """CreateMembers is used to send invitations to accounts. For the organization behavior graph, the Detective
        administrator account uses CreateMembers to enable organization accounts as member accounts. For invited
        accounts, CreateMembers sends a request to invite the specified Amazon Web Services accounts to be member
        accounts in the behavior graph. This operation can only be called by the administrator account for a behavior
        graph. CreateMembers verifies the accounts and then invites the verified accounts. The administrator can
        optionally specify to not send invitation emails to the member accounts. This would be used when the
        administrator manages their member accounts centrally. For organization accounts in the organization behavior
        graph, CreateMembers attempts to enable the accounts. The organization accounts do not receive invitations. The
        request provides the behavior graph ARN and the list of accounts to invite or to enable. The response separates
        the requested accounts into two lists: The accounts that CreateMembers was able to process. For invited
        accounts, includes member accounts that are being verified, that have passed verification and are to be invited,
        and that have fa

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/members"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphMembersRequest | GraphMembersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMembersResponse],
            error_mapper=create_members_error_mapper,
            request_options=request_options,
        )

    async def delete_graph(
        self,
        *,
        body: GraphRemovalRequest | GraphRemovalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteGraphErrorBody]:
        """Disables the specified behavior graph and queues it to be deleted. This operation removes the behavior graph
        from each member account's list of behavior graphs. DeleteGraph can only be called by the administrator account
        for a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphRemovalRequest | GraphRemovalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_graph_error_mapper,
            request_options=request_options,
        )

    async def delete_members(
        self,
        *,
        body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMembersResponse, DeleteMembersErrorBody]:
        """Removes the specified member accounts from the behavior graph. The removed accounts no longer contribute data
        to the behavior graph. This operation can only be called by the administrator account for the behavior graph.
        For invited accounts, the removed accounts are deleted from the list of accounts in the behavior graph. To
        restore the account, the administrator account must send another invitation. For organization accounts in the
        organization behavior graph, the Detective administrator account can always enable the organization account
        again. Organization accounts that are not enabled as member accounts are not included in the ListMembers results
        for the organization behavior graph. An administrator account cannot use DeleteMembers to remove their own
        account from the behavior graph. To disable a behavior graph, the administrator account uses the DeleteGraph API
        method.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/members/removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteMembersResponse],
            error_mapper=delete_members_error_mapper,
            request_options=request_options,
        )

    async def get_members(
        self,
        *,
        body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMembersResponse, GetMembersErrorBody]:
        """Returns the membership details for specified member accounts for a behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/members/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphMembersGetRequest | GraphMembersGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMembersResponse],
            error_mapper=get_members_error_mapper,
            request_options=request_options,
        )

    async def list_datasource_packages2(
        self,
        *,
        body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasourcePackagesResponse, ListDatasourcePackages2ErrorBody]:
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
            error_mapper=list_datasource_packages2_error_mapper,
            request_options=request_options,
        )

    async def list_graphs(
        self,
        *,
        body: GraphsListRequest | GraphsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGraphsResponse, ListGraphsErrorBody]:
        """Returns the list of behavior graphs that the calling account is an administrator account of. This operation
        can only be called by an administrator account. Because an account can currently only be the administrator of
        one behavior graph within a Region, the results always contain a single behavior graph.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graphs/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphsListRequest | GraphsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGraphsResponse],
            error_mapper=list_graphs_error_mapper,
            request_options=request_options,
        )

    async def list_members(
        self,
        *,
        body: GraphMembersListRequest | GraphMembersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembersErrorBody]:
        """Retrieves the list of member accounts for a behavior graph. For invited accounts, the results do not include
        member accounts that were removed from the behavior graph. For the organization behavior graph, the results do
        not include organization accounts that the Detective administrator account has not enabled as member accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/members/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphMembersListRequest | GraphMembersListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMembersResponse],
            error_mapper=list_members_error_mapper,
            request_options=request_options,
        )

    async def start_monitoring_member(
        self,
        *,
        body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, StartMonitoringMemberErrorBody]:
        """Sends a request to enable data ingest for a member account that has a status of ACCEPTED_BUT_DISABLED. For
        valid member accounts, the status is updated as follows. If Detective enabled the member account, then the new
        status is ENABLED. If Detective cannot enable the member account, the status remains ACCEPTED_BUT_DISABLED.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/graph/member/monitoringstate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=start_monitoring_member_error_mapper,
            request_options=request_options,
        )

    async def update_datasource_packages2(
        self,
        *,
        body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateDatasourcePackages2ErrorBody]:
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
            error_mapper=update_datasource_packages2_error_mapper,
            request_options=request_options,
        )
