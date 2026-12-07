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
from ..errors.create_members2_error import CreateMembers2ErrorBody, create_members2_error_mapper
from ..errors.delete_members2_error import DeleteMembers2ErrorBody, delete_members2_error_mapper
from ..errors.get_members2_error import GetMembers2ErrorBody, get_members2_error_mapper
from ..errors.list_members2_error import ListMembers2ErrorBody, list_members2_error_mapper
from ..errors.start_monitoring_member2_error import (
    StartMonitoringMember2ErrorBody,
    start_monitoring_member2_error_mapper,
)
from ..models.create_members_response import CreateMembersResponse
from ..models.delete_members_response import DeleteMembersResponse
from ..models.get_members_response import GetMembersResponse
from ..models.graph_member_monitoringstate_request import (
    GraphMemberMonitoringstateRequest,
    GraphMemberMonitoringstateRequestDict,
)
from ..models.graph_members_get_request import GraphMembersGetRequest, GraphMembersGetRequestDict
from ..models.graph_members_list_request import GraphMembersListRequest, GraphMembersListRequestDict
from ..models.graph_members_removal_request import GraphMembersRemovalRequest, GraphMembersRemovalRequestDict
from ..models.graph_members_request import GraphMembersRequest, GraphMembersRequestDict
from ..models.list_members_response import ListMembersResponse
from ..server.server import Server


class Members:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MembersWithRawResponse(client, server, auth)

    def create_members2(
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
        return unwrap(self._with_raw_response.create_members2(body=body, request_options=request_options))

    def delete_members2(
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
        return unwrap(self._with_raw_response.delete_members2(body=body, request_options=request_options))

    def get_members2(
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
        return unwrap(self._with_raw_response.get_members2(body=body, request_options=request_options))

    def list_members2(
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
        return unwrap(self._with_raw_response.list_members2(body=body, request_options=request_options))

    def start_monitoring_member2(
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
        return unwrap(self._with_raw_response.start_monitoring_member2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MembersWithRawResponse:
        return self._with_raw_response


class AsyncMembers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMembersWithRawResponse(client, server, auth)

    async def create_members2(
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
        return unwrap(await self._with_raw_response.create_members2(body=body, request_options=request_options))

    async def delete_members2(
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
        return unwrap(await self._with_raw_response.delete_members2(body=body, request_options=request_options))

    async def get_members2(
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
        return unwrap(await self._with_raw_response.get_members2(body=body, request_options=request_options))

    async def list_members2(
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
        return unwrap(await self._with_raw_response.list_members2(body=body, request_options=request_options))

    async def start_monitoring_member2(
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
        return unwrap(
            await self._with_raw_response.start_monitoring_member2(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMembersWithRawResponse:
        return self._with_raw_response


class MembersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_members2(
        self,
        *,
        body: GraphMembersRequest | GraphMembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMembersResponse, CreateMembers2ErrorBody]:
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
            error_mapper=create_members2_error_mapper,
            request_options=request_options,
        )

    def delete_members2(
        self,
        *,
        body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMembersResponse, DeleteMembers2ErrorBody]:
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
            error_mapper=delete_members2_error_mapper,
            request_options=request_options,
        )

    def get_members2(
        self,
        *,
        body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMembersResponse, GetMembers2ErrorBody]:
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
            error_mapper=get_members2_error_mapper,
            request_options=request_options,
        )

    def list_members2(
        self,
        *,
        body: GraphMembersListRequest | GraphMembersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembers2ErrorBody]:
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
            error_mapper=list_members2_error_mapper,
            request_options=request_options,
        )

    def start_monitoring_member2(
        self,
        *,
        body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, StartMonitoringMember2ErrorBody]:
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
            error_mapper=start_monitoring_member2_error_mapper,
            request_options=request_options,
        )


class AsyncMembersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_members2(
        self,
        *,
        body: GraphMembersRequest | GraphMembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMembersResponse, CreateMembers2ErrorBody]:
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
            error_mapper=create_members2_error_mapper,
            request_options=request_options,
        )

    async def delete_members2(
        self,
        *,
        body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMembersResponse, DeleteMembers2ErrorBody]:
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
            error_mapper=delete_members2_error_mapper,
            request_options=request_options,
        )

    async def get_members2(
        self,
        *,
        body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMembersResponse, GetMembers2ErrorBody]:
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
            error_mapper=get_members2_error_mapper,
            request_options=request_options,
        )

    async def list_members2(
        self,
        *,
        body: GraphMembersListRequest | GraphMembersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembers2ErrorBody]:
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
            error_mapper=list_members2_error_mapper,
            request_options=request_options,
        )

    async def start_monitoring_member2(
        self,
        *,
        body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, StartMonitoringMember2ErrorBody]:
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
            error_mapper=start_monitoring_member2_error_mapper,
            request_options=request_options,
        )
