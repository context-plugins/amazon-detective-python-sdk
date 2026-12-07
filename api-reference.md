# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonDetectiveClient](amazon_detective/client.py)

## DataSources

> Source: [DataSources](amazon_detective/apis/data_sources.py)

<details>
<summary><code>def batch_get_graph_member_datasources(*, body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetGraphMemberDatasourcesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets data source package information for the behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_sources.batch_get_graph_member_datasources()
    # TODO: Handle 'response' of type BatchGetGraphMemberDatasourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetGraphMemberDatasourcesErrorBody
```

**Async**

```python
try:
    response = await async_client.data_sources.batch_get_graph_member_datasources()
    # TODO: Handle 'response' of type BatchGetGraphMemberDatasourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetGraphMemberDatasourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphDatasourcesGetRequest](amazon_detective/models/graph_datasources_get_request.py) \| [GraphDatasourcesGetRequestDict](amazon_detective/models/graph_datasources_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetGraphMemberDatasourcesResponse](amazon_detective/models/batch_get_graph_member_datasources_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[BatchGetGraphMemberDatasourcesErrorBody](amazon_detective/errors/batch_get_graph_member_datasources_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_membership_datasources(*, body: MembershipDatasourcesGetRequest | MembershipDatasourcesGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetMembershipDatasourcesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information on the data source package history for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_sources.batch_get_membership_datasources()
    # TODO: Handle 'response' of type BatchGetMembershipDatasourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetMembershipDatasourcesErrorBody
```

**Async**

```python
try:
    response = await async_client.data_sources.batch_get_membership_datasources()
    # TODO: Handle 'response' of type BatchGetMembershipDatasourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetMembershipDatasourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MembershipDatasourcesGetRequest](amazon_detective/models/membership_datasources_get_request.py) \| [MembershipDatasourcesGetRequestDict](amazon_detective/models/membership_datasources_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetMembershipDatasourcesResponse](amazon_detective/models/batch_get_membership_datasources_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[BatchGetMembershipDatasourcesErrorBody](amazon_detective/errors/batch_get_membership_datasources_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_datasource_packages(*, body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDatasourcePackagesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists data source packages in the behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_sources.list_datasource_packages()
    # TODO: Handle 'response' of type ListDatasourcePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDatasourcePackagesErrorBody
```

**Async**

```python
try:
    response = await async_client.data_sources.list_datasource_packages()
    # TODO: Handle 'response' of type ListDatasourcePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDatasourcePackagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphDatasourcesListRequest](amazon_detective/models/graph_datasources_list_request.py) \| [GraphDatasourcesListRequestDict](amazon_detective/models/graph_datasources_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListDatasourcePackagesResponse](amazon_detective/models/list_datasource_packages_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[ListDatasourcePackagesErrorBody](amazon_detective/errors/list_datasource_packages_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_datasource_packages(*, body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a data source package for the Detective behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_sources.update_datasource_packages()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDatasourcePackagesErrorBody
```

**Async**

```python
try:
    response = await async_client.data_sources.update_datasource_packages()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDatasourcePackagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphDatasourcesUpdateRequest](amazon_detective/models/graph_datasources_update_request.py) \| [GraphDatasourcesUpdateRequestDict](amazon_detective/models/graph_datasources_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[UpdateDatasourcePackagesErrorBody](amazon_detective/errors/update_datasource_packages_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_detective/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GraphApi

> Source: [GraphApi](amazon_detective/apis/graph_api.py)

<details>
<summary><code>def batch_get_graph_member_datasources2(*, body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetGraphMemberDatasourcesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets data source package information for the behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.batch_get_graph_member_datasources2()
    # TODO: Handle 'response' of type BatchGetGraphMemberDatasourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetGraphMemberDatasources2ErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.batch_get_graph_member_datasources2()
    # TODO: Handle 'response' of type BatchGetGraphMemberDatasourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetGraphMemberDatasources2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphDatasourcesGetRequest](amazon_detective/models/graph_datasources_get_request.py) \| [GraphDatasourcesGetRequestDict](amazon_detective/models/graph_datasources_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetGraphMemberDatasourcesResponse](amazon_detective/models/batch_get_graph_member_datasources_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[BatchGetGraphMemberDatasources2ErrorBody](amazon_detective/errors/batch_get_graph_member_datasources2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_graph(*, body: GraphRequest | GraphRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateGraphResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new behavior graph for the calling account, and sets that account as the administrator account. This operation is called by the account that is enabling Detective. The operation also enables Detective for the calling account in the currently selected Region. It returns the ARN of the new behavior graph. CreateGraph triggers a process to create the corresponding data tables for the new behavior graph. An account can only be the administrator account for one behavior graph within a Region. If the same account calls CreateGraph with the same administrator account, it always returns the same behavior graph ARN. It does not create a new behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.create_graph()
    # TODO: Handle 'response' of type CreateGraphResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGraphErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.create_graph()
    # TODO: Handle 'response' of type CreateGraphResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGraphErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphRequest](amazon_detective/models/graph_request.py) \| [GraphRequestDict](amazon_detective/models/graph_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateGraphResponse](amazon_detective/models/create_graph_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[CreateGraphErrorBody](amazon_detective/errors/create_graph_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[ServiceQuotaExceededException](amazon_detective/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_detective/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_members(*, body: GraphMembersRequest | GraphMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CreateMembers is used to send invitations to accounts. For the organization behavior graph, the Detective administrator account uses CreateMembers to enable organization accounts as member accounts. For invited accounts, CreateMembers sends a request to invite the specified Amazon Web Services accounts to be member accounts in the behavior graph. This operation can only be called by the administrator account for a behavior graph. CreateMembers verifies the accounts and then invites the verified accounts. The administrator can optionally specify to not send invitation emails to the member accounts. This would be used when the administrator manages their member accounts centrally. For organization accounts in the organization behavior graph, CreateMembers attempts to enable the accounts. The organization accounts do not receive invitations. The request provides the behavior graph ARN and the list of accounts to invite or to enable. The response separates the requested accounts into two lists: The accounts that CreateMembers was able to process. For invited accounts, includes member accounts that are being verified, that have passed verification and are to be invited, and that have fa

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.create_members()
    # TODO: Handle 'response' of type CreateMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.create_members()
    # TODO: Handle 'response' of type CreateMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphMembersRequest](amazon_detective/models/graph_members_request.py) \| [GraphMembersRequestDict](amazon_detective/models/graph_members_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateMembersResponse](amazon_detective/models/create_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[CreateMembersErrorBody](amazon_detective/errors/create_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_detective/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_graph(*, body: GraphRemovalRequest | GraphRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the specified behavior graph and queues it to be deleted. This operation removes the behavior graph from each member account's list of behavior graphs. DeleteGraph can only be called by the administrator account for a behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.delete_graph()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGraphErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.delete_graph()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGraphErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphRemovalRequest](amazon_detective/models/graph_removal_request.py) \| [GraphRemovalRequestDict](amazon_detective/models/graph_removal_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[DeleteGraphErrorBody](amazon_detective/errors/delete_graph_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_members(*, body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified member accounts from the behavior graph. The removed accounts no longer contribute data to the behavior graph. This operation can only be called by the administrator account for the behavior graph. For invited accounts, the removed accounts are deleted from the list of accounts in the behavior graph. To restore the account, the administrator account must send another invitation. For organization accounts in the organization behavior graph, the Detective administrator account can always enable the organization account again. Organization accounts that are not enabled as member accounts are not included in the ListMembers results for the organization behavior graph. An administrator account cannot use DeleteMembers to remove their own account from the behavior graph. To disable a behavior graph, the administrator account uses the DeleteGraph API method.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.delete_members()
    # TODO: Handle 'response' of type DeleteMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.delete_members()
    # TODO: Handle 'response' of type DeleteMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphMembersRemovalRequest](amazon_detective/models/graph_members_removal_request.py) \| [GraphMembersRemovalRequestDict](amazon_detective/models/graph_members_removal_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteMembersResponse](amazon_detective/models/delete_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[DeleteMembersErrorBody](amazon_detective/errors/delete_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_detective/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_members(*, body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the membership details for specified member accounts for a behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.get_members()
    # TODO: Handle 'response' of type GetMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.get_members()
    # TODO: Handle 'response' of type GetMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphMembersGetRequest](amazon_detective/models/graph_members_get_request.py) \| [GraphMembersGetRequestDict](amazon_detective/models/graph_members_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMembersResponse](amazon_detective/models/get_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[GetMembersErrorBody](amazon_detective/errors/get_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_datasource_packages2(*, body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDatasourcePackagesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists data source packages in the behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.list_datasource_packages2()
    # TODO: Handle 'response' of type ListDatasourcePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDatasourcePackages2ErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.list_datasource_packages2()
    # TODO: Handle 'response' of type ListDatasourcePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDatasourcePackages2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphDatasourcesListRequest](amazon_detective/models/graph_datasources_list_request.py) \| [GraphDatasourcesListRequestDict](amazon_detective/models/graph_datasources_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListDatasourcePackagesResponse](amazon_detective/models/list_datasource_packages_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[ListDatasourcePackages2ErrorBody](amazon_detective/errors/list_datasource_packages2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_graphs(*, body: GraphsListRequest | GraphsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListGraphsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of behavior graphs that the calling account is an administrator account of. This operation can only be called by an administrator account. Because an account can currently only be the administrator of one behavior graph within a Region, the results always contain a single behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.list_graphs()
    # TODO: Handle 'response' of type ListGraphsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGraphsErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.list_graphs()
    # TODO: Handle 'response' of type ListGraphsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGraphsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphsListRequest](amazon_detective/models/graphs_list_request.py) \| [GraphsListRequestDict](amazon_detective/models/graphs_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListGraphsResponse](amazon_detective/models/list_graphs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[ListGraphsErrorBody](amazon_detective/errors/list_graphs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_members(*, body: GraphMembersListRequest | GraphMembersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the list of member accounts for a behavior graph. For invited accounts, the results do not include member accounts that were removed from the behavior graph. For the organization behavior graph, the results do not include organization accounts that the Detective administrator account has not enabled as member accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.list_members()
    # TODO: Handle 'response' of type ListMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.list_members()
    # TODO: Handle 'response' of type ListMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphMembersListRequest](amazon_detective/models/graph_members_list_request.py) \| [GraphMembersListRequestDict](amazon_detective/models/graph_members_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListMembersResponse](amazon_detective/models/list_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[ListMembersErrorBody](amazon_detective/errors/list_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_monitoring_member(*, body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a request to enable data ingest for a member account that has a status of ACCEPTED_BUT_DISABLED. For valid member accounts, the status is updated as follows. If Detective enabled the member account, then the new status is ENABLED. If Detective cannot enable the member account, the status remains ACCEPTED_BUT_DISABLED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.start_monitoring_member()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartMonitoringMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.start_monitoring_member()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartMonitoringMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphMemberMonitoringstateRequest](amazon_detective/models/graph_member_monitoringstate_request.py) \| [GraphMemberMonitoringstateRequestDict](amazon_detective/models/graph_member_monitoringstate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[StartMonitoringMemberErrorBody](amazon_detective/errors/start_monitoring_member_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_detective/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_detective/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_datasource_packages2(*, body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a data source package for the Detective behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.graph_api.update_datasource_packages2()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDatasourcePackages2ErrorBody
```

**Async**

```python
try:
    response = await async_client.graph_api.update_datasource_packages2()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDatasourcePackages2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphDatasourcesUpdateRequest](amazon_detective/models/graph_datasources_update_request.py) \| [GraphDatasourcesUpdateRequestDict](amazon_detective/models/graph_datasources_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[UpdateDatasourcePackages2ErrorBody](amazon_detective/errors/update_datasource_packages2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_detective/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Investigations

> Source: [Investigations](amazon_detective/apis/investigations.py)

<details>
<summary><code>def get_investigation(*, body: InvestigationsGetInvestigationRequest | InvestigationsGetInvestigationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetInvestigationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with a high level of confidence) identify malicious activity or a security incident. GetInvestigation returns the investigation results of an investigation for a behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.investigations.get_investigation()
    # TODO: Handle 'response' of type GetInvestigationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInvestigationErrorBody
```

**Async**

```python
try:
    response = await async_client.investigations.get_investigation()
    # TODO: Handle 'response' of type GetInvestigationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInvestigationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvestigationsGetInvestigationRequest](amazon_detective/models/investigations_get_investigation_request.py) \| [InvestigationsGetInvestigationRequestDict](amazon_detective/models/investigations_get_investigation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetInvestigationResponse](amazon_detective/models/get_investigation_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[GetInvestigationErrorBody](amazon_detective/errors/get_investigation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_detective/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_indicators(*, body: InvestigationsListIndicatorsRequest | InvestigationsListIndicatorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIndicatorsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the indicators from an investigation. You can use the information from the indicators to determine if an IAM user and/or IAM role is involved in an unusual activity that could indicate malicious behavior and its impact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.investigations.list_indicators()
    # TODO: Handle 'response' of type ListIndicatorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIndicatorsErrorBody
```

**Async**

```python
try:
    response = await async_client.investigations.list_indicators()
    # TODO: Handle 'response' of type ListIndicatorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIndicatorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvestigationsListIndicatorsRequest](amazon_detective/models/investigations_list_indicators_request.py) \| [InvestigationsListIndicatorsRequestDict](amazon_detective/models/investigations_list_indicators_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListIndicatorsResponse](amazon_detective/models/list_indicators_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[ListIndicatorsErrorBody](amazon_detective/errors/list_indicators_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_detective/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_investigations(*, body: InvestigationsListInvestigationsRequest | InvestigationsListInvestigationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListInvestigationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with a high level of confidence) identify malicious activity or a security incident. ListInvestigations lists all active Detective investigations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.investigations.list_investigations()
    # TODO: Handle 'response' of type ListInvestigationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInvestigationsErrorBody
```

**Async**

```python
try:
    response = await async_client.investigations.list_investigations()
    # TODO: Handle 'response' of type ListInvestigationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInvestigationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvestigationsListInvestigationsRequest](amazon_detective/models/investigations_list_investigations_request.py) \| [InvestigationsListInvestigationsRequestDict](amazon_detective/models/investigations_list_investigations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListInvestigationsResponse](amazon_detective/models/list_investigations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[ListInvestigationsErrorBody](amazon_detective/errors/list_investigations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_detective/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_investigation(*, body: InvestigationsStartInvestigationRequest | InvestigationsStartInvestigationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartInvestigationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with a high level of confidence) identify malicious activity or a security incident. StartInvestigation initiates an investigation on an entity in a behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.investigations.start_investigation()
    # TODO: Handle 'response' of type StartInvestigationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartInvestigationErrorBody
```

**Async**

```python
try:
    response = await async_client.investigations.start_investigation()
    # TODO: Handle 'response' of type StartInvestigationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartInvestigationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvestigationsStartInvestigationRequest](amazon_detective/models/investigations_start_investigation_request.py) \| [InvestigationsStartInvestigationRequestDict](amazon_detective/models/investigations_start_investigation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartInvestigationResponse](amazon_detective/models/start_investigation_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[StartInvestigationErrorBody](amazon_detective/errors/start_investigation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_detective/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_investigation_state(*, body: InvestigationsUpdateInvestigationStateRequest | InvestigationsUpdateInvestigationStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the state of an investigation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.investigations.update_investigation_state()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInvestigationStateErrorBody
```

**Async**

```python
try:
    response = await async_client.investigations.update_investigation_state()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInvestigationStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvestigationsUpdateInvestigationStateRequest](amazon_detective/models/investigations_update_investigation_state_request.py) \| [InvestigationsUpdateInvestigationStateRequestDict](amazon_detective/models/investigations_update_investigation_state_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[UpdateInvestigationStateErrorBody](amazon_detective/errors/update_investigation_state_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_detective/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Invitations

> Source: [Invitations](amazon_detective/apis/invitations.py)

<details>
<summary><code>def accept_invitation(*, body: InvitationRequest | InvitationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts an invitation for the member account to contribute data to a behavior graph. This operation can only be called by an invited member account. The request provides the ARN of behavior graph. The member account status in the graph must be INVITED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.invitations.accept_invitation()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptInvitationErrorBody
```

**Async**

```python
try:
    response = await async_client.invitations.accept_invitation()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptInvitationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvitationRequest](amazon_detective/models/invitation_request.py) \| [InvitationRequestDict](amazon_detective/models/invitation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[AcceptInvitationErrorBody](amazon_detective/errors/accept_invitation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_detective/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_membership(*, body: MembershipRemovalRequest | MembershipRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the member account from the specified behavior graph. This operation can only be called by an invited member account that has the ENABLED status. DisassociateMembership cannot be called by an organization account in the organization behavior graph. For the organization behavior graph, the Detective administrator account determines which organization accounts to enable or disable as member accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.invitations.disassociate_membership()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMembershipErrorBody
```

**Async**

```python
try:
    response = await async_client.invitations.disassociate_membership()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MembershipRemovalRequest](amazon_detective/models/membership_removal_request.py) \| [MembershipRemovalRequestDict](amazon_detective/models/membership_removal_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[DisassociateMembershipErrorBody](amazon_detective/errors/disassociate_membership_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_detective/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_invitations(*, body: InvitationsListRequest | InvitationsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListInvitationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the list of open and accepted behavior graph invitations for the member account. This operation can only be called by an invited member account. Open invitations are invitations that the member account has not responded to. The results do not include behavior graphs for which the member account declined the invitation. The results also do not include behavior graphs that the member account resigned from or was removed from.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.invitations.list_invitations()
    # TODO: Handle 'response' of type ListInvitationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInvitationsErrorBody
```

**Async**

```python
try:
    response = await async_client.invitations.list_invitations()
    # TODO: Handle 'response' of type ListInvitationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInvitationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvitationsListRequest](amazon_detective/models/invitations_list_request.py) \| [InvitationsListRequestDict](amazon_detective/models/invitations_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListInvitationsResponse](amazon_detective/models/list_invitations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[ListInvitationsErrorBody](amazon_detective/errors/list_invitations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_invitation(*, body: InvitationRemovalRequest | InvitationRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rejects an invitation to contribute the account data to a behavior graph. This operation must be called by an invited member account that has the INVITED status. RejectInvitation cannot be called by an organization account in the organization behavior graph. In the organization behavior graph, organization accounts do not receive an invitation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.invitations.reject_invitation()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectInvitationErrorBody
```

**Async**

```python
try:
    response = await async_client.invitations.reject_invitation()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectInvitationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvitationRemovalRequest](amazon_detective/models/invitation_removal_request.py) \| [InvitationRemovalRequestDict](amazon_detective/models/invitation_removal_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[RejectInvitationErrorBody](amazon_detective/errors/reject_invitation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_detective/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Members

> Source: [Members](amazon_detective/apis/members.py)

<details>
<summary><code>def create_members2(*, body: GraphMembersRequest | GraphMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CreateMembers is used to send invitations to accounts. For the organization behavior graph, the Detective administrator account uses CreateMembers to enable organization accounts as member accounts. For invited accounts, CreateMembers sends a request to invite the specified Amazon Web Services accounts to be member accounts in the behavior graph. This operation can only be called by the administrator account for a behavior graph. CreateMembers verifies the accounts and then invites the verified accounts. The administrator can optionally specify to not send invitation emails to the member accounts. This would be used when the administrator manages their member accounts centrally. For organization accounts in the organization behavior graph, CreateMembers attempts to enable the accounts. The organization accounts do not receive invitations. The request provides the behavior graph ARN and the list of accounts to invite or to enable. The response separates the requested accounts into two lists: The accounts that CreateMembers was able to process. For invited accounts, includes member accounts that are being verified, that have passed verification and are to be invited, and that have fa

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.create_members2()
    # TODO: Handle 'response' of type CreateMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMembers2ErrorBody
```

**Async**

```python
try:
    response = await async_client.members.create_members2()
    # TODO: Handle 'response' of type CreateMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphMembersRequest](amazon_detective/models/graph_members_request.py) \| [GraphMembersRequestDict](amazon_detective/models/graph_members_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateMembersResponse](amazon_detective/models/create_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[CreateMembers2ErrorBody](amazon_detective/errors/create_members2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_detective/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_members2(*, body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified member accounts from the behavior graph. The removed accounts no longer contribute data to the behavior graph. This operation can only be called by the administrator account for the behavior graph. For invited accounts, the removed accounts are deleted from the list of accounts in the behavior graph. To restore the account, the administrator account must send another invitation. For organization accounts in the organization behavior graph, the Detective administrator account can always enable the organization account again. Organization accounts that are not enabled as member accounts are not included in the ListMembers results for the organization behavior graph. An administrator account cannot use DeleteMembers to remove their own account from the behavior graph. To disable a behavior graph, the administrator account uses the DeleteGraph API method.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.delete_members2()
    # TODO: Handle 'response' of type DeleteMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMembers2ErrorBody
```

**Async**

```python
try:
    response = await async_client.members.delete_members2()
    # TODO: Handle 'response' of type DeleteMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphMembersRemovalRequest](amazon_detective/models/graph_members_removal_request.py) \| [GraphMembersRemovalRequestDict](amazon_detective/models/graph_members_removal_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteMembersResponse](amazon_detective/models/delete_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[DeleteMembers2ErrorBody](amazon_detective/errors/delete_members2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_detective/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_members2(*, body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the membership details for specified member accounts for a behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.get_members2()
    # TODO: Handle 'response' of type GetMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMembers2ErrorBody
```

**Async**

```python
try:
    response = await async_client.members.get_members2()
    # TODO: Handle 'response' of type GetMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphMembersGetRequest](amazon_detective/models/graph_members_get_request.py) \| [GraphMembersGetRequestDict](amazon_detective/models/graph_members_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMembersResponse](amazon_detective/models/get_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[GetMembers2ErrorBody](amazon_detective/errors/get_members2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_members2(*, body: GraphMembersListRequest | GraphMembersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the list of member accounts for a behavior graph. For invited accounts, the results do not include member accounts that were removed from the behavior graph. For the organization behavior graph, the results do not include organization accounts that the Detective administrator account has not enabled as member accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.list_members2()
    # TODO: Handle 'response' of type ListMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembers2ErrorBody
```

**Async**

```python
try:
    response = await async_client.members.list_members2()
    # TODO: Handle 'response' of type ListMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphMembersListRequest](amazon_detective/models/graph_members_list_request.py) \| [GraphMembersListRequestDict](amazon_detective/models/graph_members_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListMembersResponse](amazon_detective/models/list_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[ListMembers2ErrorBody](amazon_detective/errors/list_members2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_monitoring_member2(*, body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a request to enable data ingest for a member account that has a status of ACCEPTED_BUT_DISABLED. For valid member accounts, the status is updated as follows. If Detective enabled the member account, then the new status is ENABLED. If Detective cannot enable the member account, the status remains ACCEPTED_BUT_DISABLED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.start_monitoring_member2()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartMonitoringMember2ErrorBody
```

**Async**

```python
try:
    response = await async_client.members.start_monitoring_member2()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartMonitoringMember2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GraphMemberMonitoringstateRequest](amazon_detective/models/graph_member_monitoringstate_request.py) \| [GraphMemberMonitoringstateRequestDict](amazon_detective/models/graph_member_monitoringstate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[StartMonitoringMember2ErrorBody](amazon_detective/errors/start_monitoring_member2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_detective/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_detective/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Organizations

> Source: [Organizations](amazon_detective/apis/organizations.py)

<details>
<summary><code>def describe_organization_configuration(*, body: OrgsDescribeOrganizationConfigurationRequest | OrgsDescribeOrganizationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeOrganizationConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the configuration for the organization behavior graph. Currently indicates whether to automatically enable new organization accounts as member accounts. Can only be called by the Detective administrator account for the organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.organizations.describe_organization_configuration()
    # TODO: Handle 'response' of type DescribeOrganizationConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeOrganizationConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.organizations.describe_organization_configuration()
    # TODO: Handle 'response' of type DescribeOrganizationConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeOrganizationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OrgsDescribeOrganizationConfigurationRequest](amazon_detective/models/orgs_describe_organization_configuration_request.py) \| [OrgsDescribeOrganizationConfigurationRequestDict](amazon_detective/models/orgs_describe_organization_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeOrganizationConfigurationResponse](amazon_detective/models/describe_organization_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[DescribeOrganizationConfigurationErrorBody](amazon_detective/errors/describe_organization_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_detective/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_organization_admin_account(*, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the Detective administrator account in the current Region. Deletes the organization behavior graph. Can only be called by the organization management account. Removing the Detective administrator account does not affect the delegated administrator account for Detective in Organizations. To remove the delegated administrator account in Organizations, use the Organizations API. Removing the delegated administrator account also removes the Detective administrator account in all Regions, except for Regions where the Detective administrator account is the organization management account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.organizations.disable_organization_admin_account()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableOrganizationAdminAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.organizations.disable_organization_admin_account()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableOrganizationAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[DisableOrganizationAdminAccountErrorBody](amazon_detective/errors/disable_organization_admin_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_detective/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_organization_admin_account(*, body: OrgsEnableAdminAccountRequest | OrgsEnableAdminAccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Designates the Detective administrator account for the organization in the current Region. If the account does not have Detective enabled, then enables Detective for that account and creates a new behavior graph. Can only be called by the organization management account. If the organization has a delegated administrator account in Organizations, then the Detective administrator account must be either the delegated administrator account or the organization management account. If the organization does not have a delegated administrator account in Organizations, then you can choose any account in the organization. If you choose an account other than the organization management account, Detective calls Organizations to make that account the delegated administrator account for Detective. The organization management account cannot be the delegated administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.organizations.enable_organization_admin_account()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableOrganizationAdminAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.organizations.enable_organization_admin_account()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableOrganizationAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OrgsEnableAdminAccountRequest](amazon_detective/models/orgs_enable_admin_account_request.py) \| [OrgsEnableAdminAccountRequestDict](amazon_detective/models/orgs_enable_admin_account_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[EnableOrganizationAdminAccountErrorBody](amazon_detective/errors/enable_organization_admin_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_detective/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_organization_admin_accounts(*, body: OrgsAdminAccountslistRequest | OrgsAdminAccountslistRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListOrganizationAdminAccountsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the Detective administrator account for an organization. Can only be called by the organization management account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.organizations.list_organization_admin_accounts()
    # TODO: Handle 'response' of type ListOrganizationAdminAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOrganizationAdminAccountsErrorBody
```

**Async**

```python
try:
    response = await async_client.organizations.list_organization_admin_accounts()
    # TODO: Handle 'response' of type ListOrganizationAdminAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOrganizationAdminAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OrgsAdminAccountslistRequest](amazon_detective/models/orgs_admin_accountslist_request.py) \| [OrgsAdminAccountslistRequestDict](amazon_detective/models/orgs_admin_accountslist_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListOrganizationAdminAccountsResponse](amazon_detective/models/list_organization_admin_accounts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[ListOrganizationAdminAccountsErrorBody](amazon_detective/errors/list_organization_admin_accounts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_detective/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_organization_configuration(*, body: OrgsUpdateOrganizationConfigurationRequest | OrgsUpdateOrganizationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration for the Organizations integration in the current Region. Can only be called by the Detective administrator account for the organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.organizations.update_organization_configuration()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateOrganizationConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.organizations.update_organization_configuration()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateOrganizationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OrgsUpdateOrganizationConfigurationRequest](amazon_detective/models/orgs_update_organization_configuration_request.py) \| [OrgsUpdateOrganizationConfigurationRequestDict](amazon_detective/models/orgs_update_organization_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[UpdateOrganizationConfigurationErrorBody](amazon_detective/errors/update_organization_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_detective/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_detective/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the tag values that are assigned to a behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the behavior graph for which to retrieve the tag values. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_detective/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_detective/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies tag values to a behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the behavior graph to assign the tags to. |
| <code>body</code> | <code>[TagsRequest](amazon_detective/models/tags_request.py) \| [TagsRequestDict](amazon_detective/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_detective/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a behavior graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the behavior graph to remove the tags from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys of the tags to remove from the behavior graph. You can remove up to 50 tags at a time. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_detective/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_detective/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_detective/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_detective/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_detective/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_detective/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_detective/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_detective/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

