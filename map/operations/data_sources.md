<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataSources — operations

Accessor: `client.data_sources` · Source: `amazon_detective/apis/data_sources.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_sources.batch_get_graph_member_datasources

- **Route**: `POST /graph/datasources/get`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_graph_member_datasources(*, body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetGraphMemberDatasourcesResponse`
- **Returns (raw)**: `ApiResult[BatchGetGraphMemberDatasourcesResponse, BatchGetGraphMemberDatasourcesErrorBody]`
- **Error**: `BatchGetGraphMemberDatasourcesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphDatasourcesGetRequest` | `amazon_detective/models/graph_datasources_get_request.py` |
| `GraphDatasourcesGetRequestDict` | `amazon_detective/models/graph_datasources_get_request.py` |
| `BatchGetGraphMemberDatasourcesResponse` | `amazon_detective/models/batch_get_graph_member_datasources_response.py` |
| `BatchGetGraphMemberDatasourcesErrorBody` | `amazon_detective/errors/batch_get_graph_member_datasources_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.data_sources.batch_get_membership_datasources

- **Route**: `POST /membership/datasources/get`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_membership_datasources(*, body: MembershipDatasourcesGetRequest | MembershipDatasourcesGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetMembershipDatasourcesResponse`
- **Returns (raw)**: `ApiResult[BatchGetMembershipDatasourcesResponse, BatchGetMembershipDatasourcesErrorBody]`
- **Error**: `BatchGetMembershipDatasourcesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipDatasourcesGetRequest` | `amazon_detective/models/membership_datasources_get_request.py` |
| `MembershipDatasourcesGetRequestDict` | `amazon_detective/models/membership_datasources_get_request.py` |
| `BatchGetMembershipDatasourcesResponse` | `amazon_detective/models/batch_get_membership_datasources_response.py` |
| `BatchGetMembershipDatasourcesErrorBody` | `amazon_detective/errors/batch_get_membership_datasources_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.data_sources.list_datasource_packages

- **Route**: `POST /graph/datasources/list`
- **Auth**: `sigv4`
- **Signature**: `def list_datasource_packages(*, body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListDatasourcePackagesResponse`
- **Returns (raw)**: `ApiResult[ListDatasourcePackagesResponse, ListDatasourcePackagesErrorBody]`
- **Error**: `ListDatasourcePackagesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphDatasourcesListRequest` | `amazon_detective/models/graph_datasources_list_request.py` |
| `GraphDatasourcesListRequestDict` | `amazon_detective/models/graph_datasources_list_request.py` |
| `ListDatasourcePackagesResponse` | `amazon_detective/models/list_datasource_packages_response.py` |
| `ListDatasourcePackagesErrorBody` | `amazon_detective/errors/list_datasource_packages_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.data_sources.update_datasource_packages

- **Route**: `POST /graph/datasources/update`
- **Auth**: `sigv4`
- **Signature**: `def update_datasource_packages(*, body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateDatasourcePackagesErrorBody]`
- **Error**: `UpdateDatasourcePackagesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphDatasourcesUpdateRequest` | `amazon_detective/models/graph_datasources_update_request.py` |
| `GraphDatasourcesUpdateRequestDict` | `amazon_detective/models/graph_datasources_update_request.py` |
| `UpdateDatasourcePackagesErrorBody` | `amazon_detective/errors/update_datasource_packages_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_detective/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

