<!-- Generated file — do not edit; regenerated with the SDK. -->

# Organizations — operations

Accessor: `client.organizations` · Source: `amazon_detective/apis/organizations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.organizations.describe_organization_configuration

- **Route**: `POST /orgs/describeOrganizationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_organization_configuration(*, body: OrgsDescribeOrganizationConfigurationRequest | OrgsDescribeOrganizationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeOrganizationConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]`
- **Error**: `DescribeOrganizationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `TooManyRequestsException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrgsDescribeOrganizationConfigurationRequest` | `amazon_detective/models/orgs_describe_organization_configuration_request.py` |
| `OrgsDescribeOrganizationConfigurationRequestDict` | `amazon_detective/models/orgs_describe_organization_configuration_request.py` |
| `DescribeOrganizationConfigurationResponse` | `amazon_detective/models/describe_organization_configuration_response.py` |
| `DescribeOrganizationConfigurationErrorBody` | `amazon_detective/errors/describe_organization_configuration_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `TooManyRequestsException` | `amazon_detective/models/too_many_requests_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.organizations.disable_organization_admin_account

- **Route**: `POST /orgs/disableAdminAccount`
- **Auth**: `sigv4`
- **Signature**: `def disable_organization_admin_account(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisableOrganizationAdminAccountErrorBody]`
- **Error**: `DisableOrganizationAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `TooManyRequestsException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisableOrganizationAdminAccountErrorBody` | `amazon_detective/errors/disable_organization_admin_account_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `TooManyRequestsException` | `amazon_detective/models/too_many_requests_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.organizations.enable_organization_admin_account

- **Route**: `POST /orgs/enableAdminAccount`
- **Auth**: `sigv4`
- **Signature**: `def enable_organization_admin_account(*, body: OrgsEnableAdminAccountRequest | OrgsEnableAdminAccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, EnableOrganizationAdminAccountErrorBody]`
- **Error**: `EnableOrganizationAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `TooManyRequestsException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrgsEnableAdminAccountRequest` | `amazon_detective/models/orgs_enable_admin_account_request.py` |
| `OrgsEnableAdminAccountRequestDict` | `amazon_detective/models/orgs_enable_admin_account_request.py` |
| `EnableOrganizationAdminAccountErrorBody` | `amazon_detective/errors/enable_organization_admin_account_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `TooManyRequestsException` | `amazon_detective/models/too_many_requests_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.organizations.list_organization_admin_accounts

- **Route**: `POST /orgs/adminAccountslist`
- **Auth**: `sigv4`
- **Signature**: `def list_organization_admin_accounts(*, body: OrgsAdminAccountslistRequest | OrgsAdminAccountslistRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListOrganizationAdminAccountsResponse`
- **Returns (raw)**: `ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]`
- **Error**: `ListOrganizationAdminAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `TooManyRequestsException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrgsAdminAccountslistRequest` | `amazon_detective/models/orgs_admin_accountslist_request.py` |
| `OrgsAdminAccountslistRequestDict` | `amazon_detective/models/orgs_admin_accountslist_request.py` |
| `ListOrganizationAdminAccountsResponse` | `amazon_detective/models/list_organization_admin_accounts_response.py` |
| `ListOrganizationAdminAccountsErrorBody` | `amazon_detective/errors/list_organization_admin_accounts_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `TooManyRequestsException` | `amazon_detective/models/too_many_requests_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.organizations.update_organization_configuration

- **Route**: `POST /orgs/updateOrganizationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_organization_configuration(*, body: OrgsUpdateOrganizationConfigurationRequest | OrgsUpdateOrganizationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateOrganizationConfigurationErrorBody]`
- **Error**: `UpdateOrganizationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `TooManyRequestsException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrgsUpdateOrganizationConfigurationRequest` | `amazon_detective/models/orgs_update_organization_configuration_request.py` |
| `OrgsUpdateOrganizationConfigurationRequestDict` | `amazon_detective/models/orgs_update_organization_configuration_request.py` |
| `UpdateOrganizationConfigurationErrorBody` | `amazon_detective/errors/update_organization_configuration_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `TooManyRequestsException` | `amazon_detective/models/too_many_requests_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

