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
from ..errors.describe_organization_configuration_error import (
    DescribeOrganizationConfigurationErrorBody,
    describe_organization_configuration_error_mapper,
)
from ..errors.disable_organization_admin_account_error import (
    DisableOrganizationAdminAccountErrorBody,
    disable_organization_admin_account_error_mapper,
)
from ..errors.enable_organization_admin_account_error import (
    EnableOrganizationAdminAccountErrorBody,
    enable_organization_admin_account_error_mapper,
)
from ..errors.list_organization_admin_accounts_error import (
    ListOrganizationAdminAccountsErrorBody,
    list_organization_admin_accounts_error_mapper,
)
from ..errors.update_organization_configuration_error import (
    UpdateOrganizationConfigurationErrorBody,
    update_organization_configuration_error_mapper,
)
from ..models.describe_organization_configuration_response import DescribeOrganizationConfigurationResponse
from ..models.list_organization_admin_accounts_response import ListOrganizationAdminAccountsResponse
from ..models.orgs_admin_accountslist_request import OrgsAdminAccountslistRequest, OrgsAdminAccountslistRequestDict
from ..models.orgs_describe_organization_configuration_request import (
    OrgsDescribeOrganizationConfigurationRequest,
    OrgsDescribeOrganizationConfigurationRequestDict,
)
from ..models.orgs_enable_admin_account_request import OrgsEnableAdminAccountRequest, OrgsEnableAdminAccountRequestDict
from ..models.orgs_update_organization_configuration_request import (
    OrgsUpdateOrganizationConfigurationRequest,
    OrgsUpdateOrganizationConfigurationRequestDict,
)
from ..server.server import Server


class Organizations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OrganizationsWithRawResponse(client, server, auth)

    def describe_organization_configuration(
        self,
        *,
        body: (
            OrgsDescribeOrganizationConfigurationRequest | OrgsDescribeOrganizationConfigurationRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeOrganizationConfigurationResponse:
        """Returns information about the configuration for the organization behavior graph. Currently indicates whether
        to automatically enable new organization accounts as member accounts. Can only be called by the Detective
        administrator account for the organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException TooManyRequestsException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | TooManyRequestsException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_organization_configuration(body=body, request_options=request_options)
        )

    def disable_organization_admin_account(self, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Removes the Detective administrator account in the current Region. Deletes the organization behavior graph.
        Can only be called by the organization management account. Removing the Detective administrator account does not
        affect the delegated administrator account for Detective in Organizations. To remove the delegated administrator
        account in Organizations, use the Organizations API. Removing the delegated administrator account also removes
        the Detective administrator account in all Regions, except for Regions where the Detective administrator account
        is the organization management account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException TooManyRequestsException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | TooManyRequestsException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.disable_organization_admin_account(request_options=request_options))

    def enable_organization_admin_account(
        self,
        *,
        body: OrgsEnableAdminAccountRequest | OrgsEnableAdminAccountRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Designates the Detective administrator account for the organization in the current Region. If the account
        does not have Detective enabled, then enables Detective for that account and creates a new behavior graph. Can
        only be called by the organization management account. If the organization has a delegated administrator account
        in Organizations, then the Detective administrator account must be either the delegated administrator account or
        the organization management account. If the organization does not have a delegated administrator account in
        Organizations, then you can choose any account in the organization. If you choose an account other than the
        organization management account, Detective calls Organizations to make that account the delegated administrator
        account for Detective. The organization management account cannot be the delegated administrator account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException TooManyRequestsException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | TooManyRequestsException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.enable_organization_admin_account(body=body, request_options=request_options)
        )

    def list_organization_admin_accounts(
        self,
        *,
        body: OrgsAdminAccountslistRequest | OrgsAdminAccountslistRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListOrganizationAdminAccountsResponse:
        """Returns information about the Detective administrator account for an organization. Can only be called by the
        organization management account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException TooManyRequestsException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | TooManyRequestsException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_organization_admin_accounts(body=body, request_options=request_options)
        )

    def update_organization_configuration(
        self,
        *,
        body: OrgsUpdateOrganizationConfigurationRequest | OrgsUpdateOrganizationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the configuration for the Organizations integration in the current Region. Can only be called by the
        Detective administrator account for the organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException TooManyRequestsException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | TooManyRequestsException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_organization_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OrganizationsWithRawResponse:
        return self._with_raw_response


class AsyncOrganizations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOrganizationsWithRawResponse(client, server, auth)

    async def describe_organization_configuration(
        self,
        *,
        body: (
            OrgsDescribeOrganizationConfigurationRequest | OrgsDescribeOrganizationConfigurationRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeOrganizationConfigurationResponse:
        """Returns information about the configuration for the organization behavior graph. Currently indicates whether
        to automatically enable new organization accounts as member accounts. Can only be called by the Detective
        administrator account for the organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException TooManyRequestsException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | TooManyRequestsException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_organization_configuration(
                body=body, request_options=request_options
            ),
        )

    async def disable_organization_admin_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Removes the Detective administrator account in the current Region. Deletes the organization behavior graph.
        Can only be called by the organization management account. Removing the Detective administrator account does not
        affect the delegated administrator account for Detective in Organizations. To remove the delegated administrator
        account in Organizations, use the Organizations API. Removing the delegated administrator account also removes
        the Detective administrator account in all Regions, except for Regions where the Detective administrator account
        is the organization management account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException TooManyRequestsException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | TooManyRequestsException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.disable_organization_admin_account(request_options=request_options))

    async def enable_organization_admin_account(
        self,
        *,
        body: OrgsEnableAdminAccountRequest | OrgsEnableAdminAccountRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Designates the Detective administrator account for the organization in the current Region. If the account
        does not have Detective enabled, then enables Detective for that account and creates a new behavior graph. Can
        only be called by the organization management account. If the organization has a delegated administrator account
        in Organizations, then the Detective administrator account must be either the delegated administrator account or
        the organization management account. If the organization does not have a delegated administrator account in
        Organizations, then you can choose any account in the organization. If you choose an account other than the
        organization management account, Detective calls Organizations to make that account the delegated administrator
        account for Detective. The organization management account cannot be the delegated administrator account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException TooManyRequestsException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | TooManyRequestsException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.enable_organization_admin_account(body=body, request_options=request_options)
        )

    async def list_organization_admin_accounts(
        self,
        *,
        body: OrgsAdminAccountslistRequest | OrgsAdminAccountslistRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListOrganizationAdminAccountsResponse:
        """Returns information about the Detective administrator account for an organization. Can only be called by the
        organization management account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException TooManyRequestsException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | TooManyRequestsException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_organization_admin_accounts(body=body, request_options=request_options)
        )

    async def update_organization_configuration(
        self,
        *,
        body: OrgsUpdateOrganizationConfigurationRequest | OrgsUpdateOrganizationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the configuration for the Organizations integration in the current Region. Can only be called by the
        Detective administrator account for the organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException TooManyRequestsException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | TooManyRequestsException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_organization_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOrganizationsWithRawResponse:
        return self._with_raw_response


class OrganizationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_organization_configuration(
        self,
        *,
        body: (
            OrgsDescribeOrganizationConfigurationRequest | OrgsDescribeOrganizationConfigurationRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]:
        """Returns information about the configuration for the organization behavior graph. Currently indicates whether
        to automatically enable new organization accounts as member accounts. Can only be called by the Detective
        administrator account for the organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/orgs/describeOrganizationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OrgsDescribeOrganizationConfigurationRequest | OrgsDescribeOrganizationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeOrganizationConfigurationResponse],
            error_mapper=describe_organization_configuration_error_mapper,
            request_options=request_options,
        )

    def disable_organization_admin_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DisableOrganizationAdminAccountErrorBody]:
        """Removes the Detective administrator account in the current Region. Deletes the organization behavior graph.
        Can only be called by the organization management account. Removing the Detective administrator account does not
        affect the delegated administrator account for Detective in Organizations. To remove the delegated administrator
        account in Organizations, use the Organizations API. Removing the delegated administrator account also removes
        the Detective administrator account in all Regions, except for Regions where the Detective administrator account
        is the organization management account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/orgs/disableAdminAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=disable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    def enable_organization_admin_account(
        self,
        *,
        body: OrgsEnableAdminAccountRequest | OrgsEnableAdminAccountRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, EnableOrganizationAdminAccountErrorBody]:
        """Designates the Detective administrator account for the organization in the current Region. If the account
        does not have Detective enabled, then enables Detective for that account and creates a new behavior graph. Can
        only be called by the organization management account. If the organization has a delegated administrator account
        in Organizations, then the Detective administrator account must be either the delegated administrator account or
        the organization management account. If the organization does not have a delegated administrator account in
        Organizations, then you can choose any account in the organization. If you choose an account other than the
        organization management account, Detective calls Organizations to make that account the delegated administrator
        account for Detective. The organization management account cannot be the delegated administrator account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/orgs/enableAdminAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OrgsEnableAdminAccountRequest | OrgsEnableAdminAccountRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=enable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    def list_organization_admin_accounts(
        self,
        *,
        body: OrgsAdminAccountslistRequest | OrgsAdminAccountslistRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]:
        """Returns information about the Detective administrator account for an organization. Can only be called by the
        organization management account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/orgs/adminAccountslist"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OrgsAdminAccountslistRequest | OrgsAdminAccountslistRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListOrganizationAdminAccountsResponse],
            error_mapper=list_organization_admin_accounts_error_mapper,
            request_options=request_options,
        )

    def update_organization_configuration(
        self,
        *,
        body: OrgsUpdateOrganizationConfigurationRequest | OrgsUpdateOrganizationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateOrganizationConfigurationErrorBody]:
        """Updates the configuration for the Organizations integration in the current Region. Can only be called by the
        Detective administrator account for the organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/orgs/updateOrganizationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OrgsUpdateOrganizationConfigurationRequest | OrgsUpdateOrganizationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_organization_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncOrganizationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_organization_configuration(
        self,
        *,
        body: (
            OrgsDescribeOrganizationConfigurationRequest | OrgsDescribeOrganizationConfigurationRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]:
        """Returns information about the configuration for the organization behavior graph. Currently indicates whether
        to automatically enable new organization accounts as member accounts. Can only be called by the Detective
        administrator account for the organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/orgs/describeOrganizationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OrgsDescribeOrganizationConfigurationRequest | OrgsDescribeOrganizationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeOrganizationConfigurationResponse],
            error_mapper=describe_organization_configuration_error_mapper,
            request_options=request_options,
        )

    async def disable_organization_admin_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DisableOrganizationAdminAccountErrorBody]:
        """Removes the Detective administrator account in the current Region. Deletes the organization behavior graph.
        Can only be called by the organization management account. Removing the Detective administrator account does not
        affect the delegated administrator account for Detective in Organizations. To remove the delegated administrator
        account in Organizations, use the Organizations API. Removing the delegated administrator account also removes
        the Detective administrator account in all Regions, except for Regions where the Detective administrator account
        is the organization management account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/orgs/disableAdminAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=disable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    async def enable_organization_admin_account(
        self,
        *,
        body: OrgsEnableAdminAccountRequest | OrgsEnableAdminAccountRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, EnableOrganizationAdminAccountErrorBody]:
        """Designates the Detective administrator account for the organization in the current Region. If the account
        does not have Detective enabled, then enables Detective for that account and creates a new behavior graph. Can
        only be called by the organization management account. If the organization has a delegated administrator account
        in Organizations, then the Detective administrator account must be either the delegated administrator account or
        the organization management account. If the organization does not have a delegated administrator account in
        Organizations, then you can choose any account in the organization. If you choose an account other than the
        organization management account, Detective calls Organizations to make that account the delegated administrator
        account for Detective. The organization management account cannot be the delegated administrator account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/orgs/enableAdminAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OrgsEnableAdminAccountRequest | OrgsEnableAdminAccountRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=enable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    async def list_organization_admin_accounts(
        self,
        *,
        body: OrgsAdminAccountslistRequest | OrgsAdminAccountslistRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]:
        """Returns information about the Detective administrator account for an organization. Can only be called by the
        organization management account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/orgs/adminAccountslist"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OrgsAdminAccountslistRequest | OrgsAdminAccountslistRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListOrganizationAdminAccountsResponse],
            error_mapper=list_organization_admin_accounts_error_mapper,
            request_options=request_options,
        )

    async def update_organization_configuration(
        self,
        *,
        body: OrgsUpdateOrganizationConfigurationRequest | OrgsUpdateOrganizationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateOrganizationConfigurationErrorBody]:
        """Updates the configuration for the Organizations integration in the current Region. Can only be called by the
        Detective administrator account for the organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/orgs/updateOrganizationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OrgsUpdateOrganizationConfigurationRequest | OrgsUpdateOrganizationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_organization_configuration_error_mapper,
            request_options=request_options,
        )
