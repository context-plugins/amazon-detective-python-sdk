<!-- Generated file — do not edit; regenerated with the SDK. -->

# GraphApi — operations

Accessor: `client.graph_api` · Source: `amazon_detective/apis/graph_api.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.graph_api.batch_get_graph_member_datasources2

- **Route**: `POST /graph/datasources/get`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_graph_member_datasources2(*, body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetGraphMemberDatasourcesResponse`
- **Returns (raw)**: `ApiResult[BatchGetGraphMemberDatasourcesResponse, BatchGetGraphMemberDatasources2ErrorBody]`
- **Error**: `BatchGetGraphMemberDatasources2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphDatasourcesGetRequest` | `amazon_detective/models/graph_datasources_get_request.py` |
| `GraphDatasourcesGetRequestDict` | `amazon_detective/models/graph_datasources_get_request.py` |
| `BatchGetGraphMemberDatasourcesResponse` | `amazon_detective/models/batch_get_graph_member_datasources_response.py` |
| `BatchGetGraphMemberDatasources2ErrorBody` | `amazon_detective/errors/batch_get_graph_member_datasources2_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.graph_api.create_graph

- **Route**: `POST /graph`
- **Auth**: `sigv4`
- **Signature**: `def create_graph(*, body: GraphRequest | GraphRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateGraphResponse`
- **Returns (raw)**: `ApiResult[CreateGraphResponse, CreateGraphErrorBody]`
- **Error**: `CreateGraphErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphRequest` | `amazon_detective/models/graph_request.py` |
| `GraphRequestDict` | `amazon_detective/models/graph_request.py` |
| `CreateGraphResponse` | `amazon_detective/models/create_graph_response.py` |
| `CreateGraphErrorBody` | `amazon_detective/errors/create_graph_error.py` |
| `ServiceQuotaExceededException` | `amazon_detective/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ConflictException` | `amazon_detective/models/conflict_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.graph_api.create_members

- **Route**: `POST /graph/members`
- **Auth**: `sigv4`
- **Signature**: `def create_members(*, body: GraphMembersRequest | GraphMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateMembersResponse`
- **Returns (raw)**: `ApiResult[CreateMembersResponse, CreateMembersErrorBody]`
- **Error**: `CreateMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphMembersRequest` | `amazon_detective/models/graph_members_request.py` |
| `GraphMembersRequestDict` | `amazon_detective/models/graph_members_request.py` |
| `CreateMembersResponse` | `amazon_detective/models/create_members_response.py` |
| `CreateMembersErrorBody` | `amazon_detective/errors/create_members_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_detective/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.graph_api.delete_graph

- **Route**: `POST /graph/removal`
- **Auth**: `sigv4`
- **Signature**: `def delete_graph(*, body: GraphRemovalRequest | GraphRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteGraphErrorBody]`
- **Error**: `DeleteGraphErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphRemovalRequest` | `amazon_detective/models/graph_removal_request.py` |
| `GraphRemovalRequestDict` | `amazon_detective/models/graph_removal_request.py` |
| `DeleteGraphErrorBody` | `amazon_detective/errors/delete_graph_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.graph_api.delete_members

- **Route**: `POST /graph/members/removal`
- **Auth**: `sigv4`
- **Signature**: `def delete_members(*, body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteMembersResponse`
- **Returns (raw)**: `ApiResult[DeleteMembersResponse, DeleteMembersErrorBody]`
- **Error**: `DeleteMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphMembersRemovalRequest` | `amazon_detective/models/graph_members_removal_request.py` |
| `GraphMembersRemovalRequestDict` | `amazon_detective/models/graph_members_removal_request.py` |
| `DeleteMembersResponse` | `amazon_detective/models/delete_members_response.py` |
| `DeleteMembersErrorBody` | `amazon_detective/errors/delete_members_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_detective/models/conflict_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.graph_api.get_members

- **Route**: `POST /graph/members/get`
- **Auth**: `sigv4`
- **Signature**: `def get_members(*, body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetMembersResponse`
- **Returns (raw)**: `ApiResult[GetMembersResponse, GetMembersErrorBody]`
- **Error**: `GetMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphMembersGetRequest` | `amazon_detective/models/graph_members_get_request.py` |
| `GraphMembersGetRequestDict` | `amazon_detective/models/graph_members_get_request.py` |
| `GetMembersResponse` | `amazon_detective/models/get_members_response.py` |
| `GetMembersErrorBody` | `amazon_detective/errors/get_members_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.graph_api.list_datasource_packages2

- **Route**: `POST /graph/datasources/list`
- **Auth**: `sigv4`
- **Signature**: `def list_datasource_packages2(*, body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListDatasourcePackagesResponse`
- **Returns (raw)**: `ApiResult[ListDatasourcePackagesResponse, ListDatasourcePackages2ErrorBody]`
- **Error**: `ListDatasourcePackages2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphDatasourcesListRequest` | `amazon_detective/models/graph_datasources_list_request.py` |
| `GraphDatasourcesListRequestDict` | `amazon_detective/models/graph_datasources_list_request.py` |
| `ListDatasourcePackagesResponse` | `amazon_detective/models/list_datasource_packages_response.py` |
| `ListDatasourcePackages2ErrorBody` | `amazon_detective/errors/list_datasource_packages2_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.graph_api.list_graphs

- **Route**: `POST /graphs/list`
- **Auth**: `sigv4`
- **Signature**: `def list_graphs(*, body: GraphsListRequest | GraphsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListGraphsResponse`
- **Returns (raw)**: `ApiResult[ListGraphsResponse, ListGraphsErrorBody]`
- **Error**: `ListGraphsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphsListRequest` | `amazon_detective/models/graphs_list_request.py` |
| `GraphsListRequestDict` | `amazon_detective/models/graphs_list_request.py` |
| `ListGraphsResponse` | `amazon_detective/models/list_graphs_response.py` |
| `ListGraphsErrorBody` | `amazon_detective/errors/list_graphs_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.graph_api.list_members

- **Route**: `POST /graph/members/list`
- **Auth**: `sigv4`
- **Signature**: `def list_members(*, body: GraphMembersListRequest | GraphMembersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListMembersResponse`
- **Returns (raw)**: `ApiResult[ListMembersResponse, ListMembersErrorBody]`
- **Error**: `ListMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphMembersListRequest` | `amazon_detective/models/graph_members_list_request.py` |
| `GraphMembersListRequestDict` | `amazon_detective/models/graph_members_list_request.py` |
| `ListMembersResponse` | `amazon_detective/models/list_members_response.py` |
| `ListMembersErrorBody` | `amazon_detective/errors/list_members_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.graph_api.start_monitoring_member

- **Route**: `POST /graph/member/monitoringstate`
- **Auth**: `sigv4`
- **Signature**: `def start_monitoring_member(*, body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, StartMonitoringMemberErrorBody]`
- **Error**: `StartMonitoringMemberErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphMemberMonitoringstateRequest` | `amazon_detective/models/graph_member_monitoringstate_request.py` |
| `GraphMemberMonitoringstateRequestDict` | `amazon_detective/models/graph_member_monitoringstate_request.py` |
| `StartMonitoringMemberErrorBody` | `amazon_detective/errors/start_monitoring_member_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_detective/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_detective/models/conflict_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.graph_api.update_datasource_packages2

- **Route**: `POST /graph/datasources/update`
- **Auth**: `sigv4`
- **Signature**: `def update_datasource_packages2(*, body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateDatasourcePackages2ErrorBody]`
- **Error**: `UpdateDatasourcePackages2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphDatasourcesUpdateRequest` | `amazon_detective/models/graph_datasources_update_request.py` |
| `GraphDatasourcesUpdateRequestDict` | `amazon_detective/models/graph_datasources_update_request.py` |
| `UpdateDatasourcePackages2ErrorBody` | `amazon_detective/errors/update_datasource_packages2_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_detective/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

