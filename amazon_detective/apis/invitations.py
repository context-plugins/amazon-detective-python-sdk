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
from ..errors.accept_invitation_error import AcceptInvitationErrorBody, accept_invitation_error_mapper
from ..errors.disassociate_membership_error import DisassociateMembershipErrorBody, disassociate_membership_error_mapper
from ..errors.list_invitations_error import ListInvitationsErrorBody, list_invitations_error_mapper
from ..errors.reject_invitation_error import RejectInvitationErrorBody, reject_invitation_error_mapper
from ..models.invitation_removal_request import InvitationRemovalRequest, InvitationRemovalRequestDict
from ..models.invitation_request import InvitationRequest, InvitationRequestDict
from ..models.invitations_list_request import InvitationsListRequest, InvitationsListRequestDict
from ..models.list_invitations_response import ListInvitationsResponse
from ..models.membership_removal_request import MembershipRemovalRequest, MembershipRemovalRequestDict
from ..server.server import Server


class Invitations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InvitationsWithRawResponse(client, server, auth)

    def accept_invitation(
        self,
        *,
        body: InvitationRequest | InvitationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Accepts an invitation for the member account to contribute data to a behavior graph. This operation can only
        be called by an invited member account. The request provides the ARN of behavior graph. The member account
        status in the graph must be INVITED.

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
        return unwrap(self._with_raw_response.accept_invitation(body=body, request_options=request_options))

    def disassociate_membership(
        self,
        *,
        body: MembershipRemovalRequest | MembershipRemovalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Removes the member account from the specified behavior graph. This operation can only be called by an invited
        member account that has the ENABLED status. DisassociateMembership cannot be called by an organization account
        in the organization behavior graph. For the organization behavior graph, the Detective administrator account
        determines which organization accounts to enable or disable as member accounts.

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
        return unwrap(self._with_raw_response.disassociate_membership(body=body, request_options=request_options))

    def list_invitations(
        self,
        *,
        body: InvitationsListRequest | InvitationsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInvitationsResponse:
        """Retrieves the list of open and accepted behavior graph invitations for the member account. This operation can
        only be called by an invited member account. Open invitations are invitations that the member account has not
        responded to. The results do not include behavior graphs for which the member account declined the invitation.
        The results also do not include behavior graphs that the member account resigned from or was removed from.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_invitations(body=body, request_options=request_options))

    def reject_invitation(
        self,
        *,
        body: InvitationRemovalRequest | InvitationRemovalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Rejects an invitation to contribute the account data to a behavior graph. This operation must be called by an
        invited member account that has the INVITED status. RejectInvitation cannot be called by an organization account
        in the organization behavior graph. In the organization behavior graph, organization accounts do not receive an
        invitation.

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
        return unwrap(self._with_raw_response.reject_invitation(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> InvitationsWithRawResponse:
        return self._with_raw_response


class AsyncInvitations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInvitationsWithRawResponse(client, server, auth)

    async def accept_invitation(
        self,
        *,
        body: InvitationRequest | InvitationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Accepts an invitation for the member account to contribute data to a behavior graph. This operation can only
        be called by an invited member account. The request provides the ARN of behavior graph. The member account
        status in the graph must be INVITED.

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
        return unwrap(await self._with_raw_response.accept_invitation(body=body, request_options=request_options))

    async def disassociate_membership(
        self,
        *,
        body: MembershipRemovalRequest | MembershipRemovalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Removes the member account from the specified behavior graph. This operation can only be called by an invited
        member account that has the ENABLED status. DisassociateMembership cannot be called by an organization account
        in the organization behavior graph. For the organization behavior graph, the Detective administrator account
        determines which organization accounts to enable or disable as member accounts.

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
        return unwrap(await self._with_raw_response.disassociate_membership(body=body, request_options=request_options))

    async def list_invitations(
        self,
        *,
        body: InvitationsListRequest | InvitationsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInvitationsResponse:
        """Retrieves the list of open and accepted behavior graph invitations for the member account. This operation can
        only be called by an invited member account. Open invitations are invitations that the member account has not
        responded to. The results do not include behavior graphs for which the member account declined the invitation.
        The results also do not include behavior graphs that the member account resigned from or was removed from.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_invitations(body=body, request_options=request_options))

    async def reject_invitation(
        self,
        *,
        body: InvitationRemovalRequest | InvitationRemovalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Rejects an invitation to contribute the account data to a behavior graph. This operation must be called by an
        invited member account that has the INVITED status. RejectInvitation cannot be called by an organization account
        in the organization behavior graph. In the organization behavior graph, organization accounts do not receive an
        invitation.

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
        return unwrap(await self._with_raw_response.reject_invitation(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInvitationsWithRawResponse:
        return self._with_raw_response


class InvitationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_invitation(
        self,
        *,
        body: InvitationRequest | InvitationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AcceptInvitationErrorBody]:
        """Accepts an invitation for the member account to contribute data to a behavior graph. This operation can only
        be called by an invited member account. The request provides the ARN of behavior graph. The member account
        status in the graph must be INVITED.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/invitation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationRequest | InvitationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=accept_invitation_error_mapper,
            request_options=request_options,
        )

    def disassociate_membership(
        self,
        *,
        body: MembershipRemovalRequest | MembershipRemovalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DisassociateMembershipErrorBody]:
        """Removes the member account from the specified behavior graph. This operation can only be called by an invited
        member account that has the ENABLED status. DisassociateMembership cannot be called by an organization account
        in the organization behavior graph. For the organization behavior graph, the Detective administrator account
        determines which organization accounts to enable or disable as member accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/membership/removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipRemovalRequest | MembershipRemovalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=disassociate_membership_error_mapper,
            request_options=request_options,
        )

    def list_invitations(
        self,
        *,
        body: InvitationsListRequest | InvitationsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]:
        """Retrieves the list of open and accepted behavior graph invitations for the member account. This operation can
        only be called by an invited member account. Open invitations are invitations that the member account has not
        responded to. The results do not include behavior graphs for which the member account declined the invitation.
        The results also do not include behavior graphs that the member account resigned from or was removed from.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitations/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationsListRequest | InvitationsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInvitationsResponse],
            error_mapper=list_invitations_error_mapper,
            request_options=request_options,
        )

    def reject_invitation(
        self,
        *,
        body: InvitationRemovalRequest | InvitationRemovalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RejectInvitationErrorBody]:
        """Rejects an invitation to contribute the account data to a behavior graph. This operation must be called by an
        invited member account that has the INVITED status. RejectInvitation cannot be called by an organization account
        in the organization behavior graph. In the organization behavior graph, organization accounts do not receive an
        invitation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitation/removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationRemovalRequest | InvitationRemovalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=reject_invitation_error_mapper,
            request_options=request_options,
        )


class AsyncInvitationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_invitation(
        self,
        *,
        body: InvitationRequest | InvitationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AcceptInvitationErrorBody]:
        """Accepts an invitation for the member account to contribute data to a behavior graph. This operation can only
        be called by an invited member account. The request provides the ARN of behavior graph. The member account
        status in the graph must be INVITED.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/invitation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationRequest | InvitationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=accept_invitation_error_mapper,
            request_options=request_options,
        )

    async def disassociate_membership(
        self,
        *,
        body: MembershipRemovalRequest | MembershipRemovalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DisassociateMembershipErrorBody]:
        """Removes the member account from the specified behavior graph. This operation can only be called by an invited
        member account that has the ENABLED status. DisassociateMembership cannot be called by an organization account
        in the organization behavior graph. For the organization behavior graph, the Detective administrator account
        determines which organization accounts to enable or disable as member accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/membership/removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipRemovalRequest | MembershipRemovalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=disassociate_membership_error_mapper,
            request_options=request_options,
        )

    async def list_invitations(
        self,
        *,
        body: InvitationsListRequest | InvitationsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]:
        """Retrieves the list of open and accepted behavior graph invitations for the member account. This operation can
        only be called by an invited member account. Open invitations are invitations that the member account has not
        responded to. The results do not include behavior graphs for which the member account declined the invitation.
        The results also do not include behavior graphs that the member account resigned from or was removed from.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitations/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationsListRequest | InvitationsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInvitationsResponse],
            error_mapper=list_invitations_error_mapper,
            request_options=request_options,
        )

    async def reject_invitation(
        self,
        *,
        body: InvitationRemovalRequest | InvitationRemovalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RejectInvitationErrorBody]:
        """Rejects an invitation to contribute the account data to a behavior graph. This operation must be called by an
        invited member account that has the INVITED status. RejectInvitation cannot be called by an organization account
        in the organization behavior graph. In the organization behavior graph, organization accounts do not receive an
        invitation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitation/removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationRemovalRequest | InvitationRemovalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=reject_invitation_error_mapper,
            request_options=request_options,
        )
