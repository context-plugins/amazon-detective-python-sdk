<!-- Generated file — do not edit; regenerated with the SDK. -->

# Members — operations

Accessor: `client.members` · Source: `amazon_detective/apis/members.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.members.create_members2

- **Route**: `POST /graph/members`
- **Auth**: `sigv4`
- **Signature**: `def create_members2(*, body: GraphMembersRequest | GraphMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateMembersResponse`
- **Returns (raw)**: `ApiResult[CreateMembersResponse, CreateMembers2ErrorBody]`
- **Error**: `CreateMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphMembersRequest` | `amazon_detective/models/graph_members_request.py` |
| `GraphMembersRequestDict` | `amazon_detective/models/graph_members_request.py` |
| `CreateMembersResponse` | `amazon_detective/models/create_members_response.py` |
| `CreateMembers2ErrorBody` | `amazon_detective/errors/create_members2_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_detective/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.members.delete_members2

- **Route**: `POST /graph/members/removal`
- **Auth**: `sigv4`
- **Signature**: `def delete_members2(*, body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteMembersResponse`
- **Returns (raw)**: `ApiResult[DeleteMembersResponse, DeleteMembers2ErrorBody]`
- **Error**: `DeleteMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphMembersRemovalRequest` | `amazon_detective/models/graph_members_removal_request.py` |
| `GraphMembersRemovalRequestDict` | `amazon_detective/models/graph_members_removal_request.py` |
| `DeleteMembersResponse` | `amazon_detective/models/delete_members_response.py` |
| `DeleteMembers2ErrorBody` | `amazon_detective/errors/delete_members2_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_detective/models/conflict_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.members.get_members2

- **Route**: `POST /graph/members/get`
- **Auth**: `sigv4`
- **Signature**: `def get_members2(*, body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetMembersResponse`
- **Returns (raw)**: `ApiResult[GetMembersResponse, GetMembers2ErrorBody]`
- **Error**: `GetMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphMembersGetRequest` | `amazon_detective/models/graph_members_get_request.py` |
| `GraphMembersGetRequestDict` | `amazon_detective/models/graph_members_get_request.py` |
| `GetMembersResponse` | `amazon_detective/models/get_members_response.py` |
| `GetMembers2ErrorBody` | `amazon_detective/errors/get_members2_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.members.list_members2

- **Route**: `POST /graph/members/list`
- **Auth**: `sigv4`
- **Signature**: `def list_members2(*, body: GraphMembersListRequest | GraphMembersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListMembersResponse`
- **Returns (raw)**: `ApiResult[ListMembersResponse, ListMembers2ErrorBody]`
- **Error**: `ListMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphMembersListRequest` | `amazon_detective/models/graph_members_list_request.py` |
| `GraphMembersListRequestDict` | `amazon_detective/models/graph_members_list_request.py` |
| `ListMembersResponse` | `amazon_detective/models/list_members_response.py` |
| `ListMembers2ErrorBody` | `amazon_detective/errors/list_members2_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.members.start_monitoring_member2

- **Route**: `POST /graph/member/monitoringstate`
- **Auth**: `sigv4`
- **Signature**: `def start_monitoring_member2(*, body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, StartMonitoringMember2ErrorBody]`
- **Error**: `StartMonitoringMember2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GraphMemberMonitoringstateRequest` | `amazon_detective/models/graph_member_monitoringstate_request.py` |
| `GraphMemberMonitoringstateRequestDict` | `amazon_detective/models/graph_member_monitoringstate_request.py` |
| `StartMonitoringMember2ErrorBody` | `amazon_detective/errors/start_monitoring_member2_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_detective/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_detective/models/conflict_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

