<!-- Generated file — do not edit; regenerated with the SDK. -->

# Investigations — operations

Accessor: `client.investigations` · Source: `amazon_detective/apis/investigations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.investigations.get_investigation

- **Route**: `POST /investigations/getInvestigation`
- **Auth**: `sigv4`
- **Signature**: `def get_investigation(*, body: InvestigationsGetInvestigationRequest | InvestigationsGetInvestigationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetInvestigationResponse`
- **Returns (raw)**: `ApiResult[GetInvestigationResponse, GetInvestigationErrorBody]`
- **Error**: `GetInvestigationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvestigationsGetInvestigationRequest` | `amazon_detective/models/investigations_get_investigation_request.py` |
| `InvestigationsGetInvestigationRequestDict` | `amazon_detective/models/investigations_get_investigation_request.py` |
| `GetInvestigationResponse` | `amazon_detective/models/get_investigation_response.py` |
| `GetInvestigationErrorBody` | `amazon_detective/errors/get_investigation_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_detective/models/too_many_requests_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.investigations.list_indicators

- **Route**: `POST /investigations/listIndicators`
- **Auth**: `sigv4`
- **Signature**: `def list_indicators(*, body: InvestigationsListIndicatorsRequest | InvestigationsListIndicatorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListIndicatorsResponse`
- **Returns (raw)**: `ApiResult[ListIndicatorsResponse, ListIndicatorsErrorBody]`
- **Error**: `ListIndicatorsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvestigationsListIndicatorsRequest` | `amazon_detective/models/investigations_list_indicators_request.py` |
| `InvestigationsListIndicatorsRequestDict` | `amazon_detective/models/investigations_list_indicators_request.py` |
| `ListIndicatorsResponse` | `amazon_detective/models/list_indicators_response.py` |
| `ListIndicatorsErrorBody` | `amazon_detective/errors/list_indicators_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_detective/models/too_many_requests_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.investigations.list_investigations

- **Route**: `POST /investigations/listInvestigations`
- **Auth**: `sigv4`
- **Signature**: `def list_investigations(*, body: InvestigationsListInvestigationsRequest | InvestigationsListInvestigationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListInvestigationsResponse`
- **Returns (raw)**: `ApiResult[ListInvestigationsResponse, ListInvestigationsErrorBody]`
- **Error**: `ListInvestigationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvestigationsListInvestigationsRequest` | `amazon_detective/models/investigations_list_investigations_request.py` |
| `InvestigationsListInvestigationsRequestDict` | `amazon_detective/models/investigations_list_investigations_request.py` |
| `ListInvestigationsResponse` | `amazon_detective/models/list_investigations_response.py` |
| `ListInvestigationsErrorBody` | `amazon_detective/errors/list_investigations_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_detective/models/too_many_requests_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.investigations.start_investigation

- **Route**: `POST /investigations/startInvestigation`
- **Auth**: `sigv4`
- **Signature**: `def start_investigation(*, body: InvestigationsStartInvestigationRequest | InvestigationsStartInvestigationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartInvestigationResponse`
- **Returns (raw)**: `ApiResult[StartInvestigationResponse, StartInvestigationErrorBody]`
- **Error**: `StartInvestigationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvestigationsStartInvestigationRequest` | `amazon_detective/models/investigations_start_investigation_request.py` |
| `InvestigationsStartInvestigationRequestDict` | `amazon_detective/models/investigations_start_investigation_request.py` |
| `StartInvestigationResponse` | `amazon_detective/models/start_investigation_response.py` |
| `StartInvestigationErrorBody` | `amazon_detective/errors/start_investigation_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_detective/models/too_many_requests_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.investigations.update_investigation_state

- **Route**: `POST /investigations/updateInvestigationState`
- **Auth**: `sigv4`
- **Signature**: `def update_investigation_state(*, body: InvestigationsUpdateInvestigationStateRequest | InvestigationsUpdateInvestigationStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateInvestigationStateErrorBody]`
- **Error**: `UpdateInvestigationStateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvestigationsUpdateInvestigationStateRequest` | `amazon_detective/models/investigations_update_investigation_state_request.py` |
| `InvestigationsUpdateInvestigationStateRequestDict` | `amazon_detective/models/investigations_update_investigation_state_request.py` |
| `UpdateInvestigationStateErrorBody` | `amazon_detective/errors/update_investigation_state_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_detective/models/too_many_requests_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

