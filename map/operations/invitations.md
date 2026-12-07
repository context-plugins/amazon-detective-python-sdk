<!-- Generated file — do not edit; regenerated with the SDK. -->

# Invitations — operations

Accessor: `client.invitations` · Source: `amazon_detective/apis/invitations.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.invitations.accept_invitation

- **Route**: `PUT /invitation`
- **Auth**: `sigv4`
- **Signature**: `def accept_invitation(*, body: InvitationRequest | InvitationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AcceptInvitationErrorBody]`
- **Error**: `AcceptInvitationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvitationRequest` | `amazon_detective/models/invitation_request.py` |
| `InvitationRequestDict` | `amazon_detective/models/invitation_request.py` |
| `AcceptInvitationErrorBody` | `amazon_detective/errors/accept_invitation_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_detective/models/conflict_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.invitations.disassociate_membership

- **Route**: `POST /membership/removal`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_membership(*, body: MembershipRemovalRequest | MembershipRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateMembershipErrorBody]`
- **Error**: `DisassociateMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipRemovalRequest` | `amazon_detective/models/membership_removal_request.py` |
| `MembershipRemovalRequestDict` | `amazon_detective/models/membership_removal_request.py` |
| `DisassociateMembershipErrorBody` | `amazon_detective/errors/disassociate_membership_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_detective/models/conflict_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.invitations.list_invitations

- **Route**: `POST /invitations/list`
- **Auth**: `sigv4`
- **Signature**: `def list_invitations(*, body: InvitationsListRequest | InvitationsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListInvitationsResponse`
- **Returns (raw)**: `ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]`
- **Error**: `ListInvitationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvitationsListRequest` | `amazon_detective/models/invitations_list_request.py` |
| `InvitationsListRequestDict` | `amazon_detective/models/invitations_list_request.py` |
| `ListInvitationsResponse` | `amazon_detective/models/list_invitations_response.py` |
| `ListInvitationsErrorBody` | `amazon_detective/errors/list_invitations_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

### client.invitations.reject_invitation

- **Route**: `POST /invitation/removal`
- **Auth**: `sigv4`
- **Signature**: `def reject_invitation(*, body: InvitationRemovalRequest | InvitationRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RejectInvitationErrorBody]`
- **Error**: `RejectInvitationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvitationRemovalRequest` | `amazon_detective/models/invitation_removal_request.py` |
| `InvitationRemovalRequestDict` | `amazon_detective/models/invitation_removal_request.py` |
| `RejectInvitationErrorBody` | `amazon_detective/errors/reject_invitation_error.py` |
| `ValidationException` | `amazon_detective/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_detective/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_detective/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_detective/models/conflict_exception.py` |
| `InternalServerException` | `amazon_detective/models/internal_server_exception.py` |

