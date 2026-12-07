# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDetectiveClient](amazon_detective/client.py)

## DataSources

> Source: [DataSources](amazon_detective/apis/data_sources.py)

<details>
<summary><code>def batch_get_graph_member_datasources(*, body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetGraphMemberDatasourcesResponse, BatchGetGraphMemberDatasourcesErrorBody]</code></summary>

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
result = client.data_sources.with_raw_response.batch_get_graph_member_datasources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetGraphMemberDatasourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetGraphMemberDatasourcesErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.batch_get_graph_member_datasources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetGraphMemberDatasourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetGraphMemberDatasourcesErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[BatchGetGraphMemberDatasourcesResponse](amazon_detective/models/batch_get_graph_member_datasources_response.py), [BatchGetGraphMemberDatasourcesErrorBody](amazon_detective/errors/batch_get_graph_member_datasources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetGraphMemberDatasourcesResponse](amazon_detective/models/batch_get_graph_member_datasources_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetGraphMemberDatasourcesErrorBody](amazon_detective/errors/batch_get_graph_member_datasources_error.py)</code>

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
<summary><code>def batch_get_membership_datasources(*, body: MembershipDatasourcesGetRequest | MembershipDatasourcesGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetMembershipDatasourcesResponse, BatchGetMembershipDatasourcesErrorBody]</code></summary>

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
result = client.data_sources.with_raw_response.batch_get_membership_datasources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetMembershipDatasourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetMembershipDatasourcesErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.batch_get_membership_datasources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetMembershipDatasourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetMembershipDatasourcesErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[BatchGetMembershipDatasourcesResponse](amazon_detective/models/batch_get_membership_datasources_response.py), [BatchGetMembershipDatasourcesErrorBody](amazon_detective/errors/batch_get_membership_datasources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetMembershipDatasourcesResponse](amazon_detective/models/batch_get_membership_datasources_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetMembershipDatasourcesErrorBody](amazon_detective/errors/batch_get_membership_datasources_error.py)</code>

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
<summary><code>def list_datasource_packages(*, body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDatasourcePackagesResponse, ListDatasourcePackagesErrorBody]</code></summary>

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
result = client.data_sources.with_raw_response.list_datasource_packages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDatasourcePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatasourcePackagesErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.list_datasource_packages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDatasourcePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatasourcePackagesErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[ListDatasourcePackagesResponse](amazon_detective/models/list_datasource_packages_response.py), [ListDatasourcePackagesErrorBody](amazon_detective/errors/list_datasource_packages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDatasourcePackagesResponse](amazon_detective/models/list_datasource_packages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDatasourcePackagesErrorBody](amazon_detective/errors/list_datasource_packages_error.py)</code>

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
<summary><code>def update_datasource_packages(*, body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateDatasourcePackagesErrorBody]</code></summary>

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
result = client.data_sources.with_raw_response.update_datasource_packages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDatasourcePackagesErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.update_datasource_packages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDatasourcePackagesErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [UpdateDatasourcePackagesErrorBody](amazon_detective/errors/update_datasource_packages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDatasourcePackagesErrorBody](amazon_detective/errors/update_datasource_packages_error.py)</code>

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
<summary><code>def batch_get_graph_member_datasources2(*, body: GraphDatasourcesGetRequest | GraphDatasourcesGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetGraphMemberDatasourcesResponse, BatchGetGraphMemberDatasources2ErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.batch_get_graph_member_datasources2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetGraphMemberDatasourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetGraphMemberDatasources2ErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.batch_get_graph_member_datasources2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetGraphMemberDatasourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetGraphMemberDatasources2ErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[BatchGetGraphMemberDatasourcesResponse](amazon_detective/models/batch_get_graph_member_datasources_response.py), [BatchGetGraphMemberDatasources2ErrorBody](amazon_detective/errors/batch_get_graph_member_datasources2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetGraphMemberDatasourcesResponse](amazon_detective/models/batch_get_graph_member_datasources_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetGraphMemberDatasources2ErrorBody](amazon_detective/errors/batch_get_graph_member_datasources2_error.py)</code>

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
<summary><code>def create_graph(*, body: GraphRequest | GraphRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGraphResponse, CreateGraphErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.create_graph()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGraphResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGraphErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.create_graph()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGraphResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGraphErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[CreateGraphResponse](amazon_detective/models/create_graph_response.py), [CreateGraphErrorBody](amazon_detective/errors/create_graph_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGraphResponse](amazon_detective/models/create_graph_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGraphErrorBody](amazon_detective/errors/create_graph_error.py)</code>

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
<summary><code>def create_members(*, body: GraphMembersRequest | GraphMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMembersResponse, CreateMembersErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.create_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMembersErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.create_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMembersErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[CreateMembersResponse](amazon_detective/models/create_members_response.py), [CreateMembersErrorBody](amazon_detective/errors/create_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMembersResponse](amazon_detective/models/create_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMembersErrorBody](amazon_detective/errors/create_members_error.py)</code>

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
<summary><code>def delete_graph(*, body: GraphRemovalRequest | GraphRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteGraphErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.delete_graph()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGraphErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.delete_graph()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGraphErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [DeleteGraphErrorBody](amazon_detective/errors/delete_graph_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteGraphErrorBody](amazon_detective/errors/delete_graph_error.py)</code>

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
<summary><code>def delete_members(*, body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteMembersResponse, DeleteMembersErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.delete_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMembersErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.delete_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMembersErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[DeleteMembersResponse](amazon_detective/models/delete_members_response.py), [DeleteMembersErrorBody](amazon_detective/errors/delete_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteMembersResponse](amazon_detective/models/delete_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMembersErrorBody](amazon_detective/errors/delete_members_error.py)</code>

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
<summary><code>def get_members(*, body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMembersResponse, GetMembersErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.get_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembersErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.get_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembersErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[GetMembersResponse](amazon_detective/models/get_members_response.py), [GetMembersErrorBody](amazon_detective/errors/get_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMembersResponse](amazon_detective/models/get_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMembersErrorBody](amazon_detective/errors/get_members_error.py)</code>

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
<summary><code>def list_datasource_packages2(*, body: GraphDatasourcesListRequest | GraphDatasourcesListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDatasourcePackagesResponse, ListDatasourcePackages2ErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.list_datasource_packages2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDatasourcePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatasourcePackages2ErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.list_datasource_packages2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDatasourcePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatasourcePackages2ErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[ListDatasourcePackagesResponse](amazon_detective/models/list_datasource_packages_response.py), [ListDatasourcePackages2ErrorBody](amazon_detective/errors/list_datasource_packages2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDatasourcePackagesResponse](amazon_detective/models/list_datasource_packages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDatasourcePackages2ErrorBody](amazon_detective/errors/list_datasource_packages2_error.py)</code>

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
<summary><code>def list_graphs(*, body: GraphsListRequest | GraphsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGraphsResponse, ListGraphsErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.list_graphs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGraphsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGraphsErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.list_graphs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGraphsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGraphsErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[ListGraphsResponse](amazon_detective/models/list_graphs_response.py), [ListGraphsErrorBody](amazon_detective/errors/list_graphs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGraphsResponse](amazon_detective/models/list_graphs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGraphsErrorBody](amazon_detective/errors/list_graphs_error.py)</code>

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
<summary><code>def list_members(*, body: GraphMembersListRequest | GraphMembersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMembersResponse, ListMembersErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.list_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembersErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.list_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembersErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[ListMembersResponse](amazon_detective/models/list_members_response.py), [ListMembersErrorBody](amazon_detective/errors/list_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMembersResponse](amazon_detective/models/list_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMembersErrorBody](amazon_detective/errors/list_members_error.py)</code>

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
<summary><code>def start_monitoring_member(*, body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, StartMonitoringMemberErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.start_monitoring_member()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMonitoringMemberErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.start_monitoring_member()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMonitoringMemberErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [StartMonitoringMemberErrorBody](amazon_detective/errors/start_monitoring_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[StartMonitoringMemberErrorBody](amazon_detective/errors/start_monitoring_member_error.py)</code>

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
<summary><code>def update_datasource_packages2(*, body: GraphDatasourcesUpdateRequest | GraphDatasourcesUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateDatasourcePackages2ErrorBody]</code></summary>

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
result = client.graph_api.with_raw_response.update_datasource_packages2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDatasourcePackages2ErrorBody
```

**Async**

```python
result = await async_client.graph_api.with_raw_response.update_datasource_packages2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDatasourcePackages2ErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [UpdateDatasourcePackages2ErrorBody](amazon_detective/errors/update_datasource_packages2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDatasourcePackages2ErrorBody](amazon_detective/errors/update_datasource_packages2_error.py)</code>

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
<summary><code>def get_investigation(*, body: InvestigationsGetInvestigationRequest | InvestigationsGetInvestigationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetInvestigationResponse, GetInvestigationErrorBody]</code></summary>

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
result = client.investigations.with_raw_response.get_investigation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInvestigationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvestigationErrorBody
```

**Async**

```python
result = await async_client.investigations.with_raw_response.get_investigation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInvestigationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvestigationErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[GetInvestigationResponse](amazon_detective/models/get_investigation_response.py), [GetInvestigationErrorBody](amazon_detective/errors/get_investigation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetInvestigationResponse](amazon_detective/models/get_investigation_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetInvestigationErrorBody](amazon_detective/errors/get_investigation_error.py)</code>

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
<summary><code>def list_indicators(*, body: InvestigationsListIndicatorsRequest | InvestigationsListIndicatorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIndicatorsResponse, ListIndicatorsErrorBody]</code></summary>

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
result = client.investigations.with_raw_response.list_indicators()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIndicatorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIndicatorsErrorBody
```

**Async**

```python
result = await async_client.investigations.with_raw_response.list_indicators()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIndicatorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIndicatorsErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[ListIndicatorsResponse](amazon_detective/models/list_indicators_response.py), [ListIndicatorsErrorBody](amazon_detective/errors/list_indicators_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIndicatorsResponse](amazon_detective/models/list_indicators_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIndicatorsErrorBody](amazon_detective/errors/list_indicators_error.py)</code>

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
<summary><code>def list_investigations(*, body: InvestigationsListInvestigationsRequest | InvestigationsListInvestigationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInvestigationsResponse, ListInvestigationsErrorBody]</code></summary>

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
result = client.investigations.with_raw_response.list_investigations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInvestigationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvestigationsErrorBody
```

**Async**

```python
result = await async_client.investigations.with_raw_response.list_investigations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInvestigationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvestigationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[ListInvestigationsResponse](amazon_detective/models/list_investigations_response.py), [ListInvestigationsErrorBody](amazon_detective/errors/list_investigations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInvestigationsResponse](amazon_detective/models/list_investigations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInvestigationsErrorBody](amazon_detective/errors/list_investigations_error.py)</code>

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
<summary><code>def start_investigation(*, body: InvestigationsStartInvestigationRequest | InvestigationsStartInvestigationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartInvestigationResponse, StartInvestigationErrorBody]</code></summary>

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
result = client.investigations.with_raw_response.start_investigation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartInvestigationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartInvestigationErrorBody
```

**Async**

```python
result = await async_client.investigations.with_raw_response.start_investigation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartInvestigationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartInvestigationErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[StartInvestigationResponse](amazon_detective/models/start_investigation_response.py), [StartInvestigationErrorBody](amazon_detective/errors/start_investigation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartInvestigationResponse](amazon_detective/models/start_investigation_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartInvestigationErrorBody](amazon_detective/errors/start_investigation_error.py)</code>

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
<summary><code>def update_investigation_state(*, body: InvestigationsUpdateInvestigationStateRequest | InvestigationsUpdateInvestigationStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateInvestigationStateErrorBody]</code></summary>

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
result = client.investigations.with_raw_response.update_investigation_state()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInvestigationStateErrorBody
```

**Async**

```python
result = await async_client.investigations.with_raw_response.update_investigation_state()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInvestigationStateErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [UpdateInvestigationStateErrorBody](amazon_detective/errors/update_investigation_state_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateInvestigationStateErrorBody](amazon_detective/errors/update_investigation_state_error.py)</code>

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
<summary><code>def accept_invitation(*, body: InvitationRequest | InvitationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, AcceptInvitationErrorBody]</code></summary>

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
result = client.invitations.with_raw_response.accept_invitation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInvitationErrorBody
```

**Async**

```python
result = await async_client.invitations.with_raw_response.accept_invitation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInvitationErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [AcceptInvitationErrorBody](amazon_detective/errors/accept_invitation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[AcceptInvitationErrorBody](amazon_detective/errors/accept_invitation_error.py)</code>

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
<summary><code>def disassociate_membership(*, body: MembershipRemovalRequest | MembershipRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DisassociateMembershipErrorBody]</code></summary>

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
result = client.invitations.with_raw_response.disassociate_membership()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMembershipErrorBody
```

**Async**

```python
result = await async_client.invitations.with_raw_response.disassociate_membership()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMembershipErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [DisassociateMembershipErrorBody](amazon_detective/errors/disassociate_membership_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateMembershipErrorBody](amazon_detective/errors/disassociate_membership_error.py)</code>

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
<summary><code>def list_invitations(*, body: InvitationsListRequest | InvitationsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]</code></summary>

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
result = client.invitations.with_raw_response.list_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvitationsErrorBody
```

**Async**

```python
result = await async_client.invitations.with_raw_response.list_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvitationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[ListInvitationsResponse](amazon_detective/models/list_invitations_response.py), [ListInvitationsErrorBody](amazon_detective/errors/list_invitations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInvitationsResponse](amazon_detective/models/list_invitations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInvitationsErrorBody](amazon_detective/errors/list_invitations_error.py)</code>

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
<summary><code>def reject_invitation(*, body: InvitationRemovalRequest | InvitationRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RejectInvitationErrorBody]</code></summary>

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
result = client.invitations.with_raw_response.reject_invitation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectInvitationErrorBody
```

**Async**

```python
result = await async_client.invitations.with_raw_response.reject_invitation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectInvitationErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [RejectInvitationErrorBody](amazon_detective/errors/reject_invitation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[RejectInvitationErrorBody](amazon_detective/errors/reject_invitation_error.py)</code>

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
<summary><code>def create_members2(*, body: GraphMembersRequest | GraphMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMembersResponse, CreateMembers2ErrorBody]</code></summary>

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
result = client.members.with_raw_response.create_members2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMembers2ErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.create_members2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMembers2ErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[CreateMembersResponse](amazon_detective/models/create_members_response.py), [CreateMembers2ErrorBody](amazon_detective/errors/create_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMembersResponse](amazon_detective/models/create_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMembers2ErrorBody](amazon_detective/errors/create_members2_error.py)</code>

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
<summary><code>def delete_members2(*, body: GraphMembersRemovalRequest | GraphMembersRemovalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteMembersResponse, DeleteMembers2ErrorBody]</code></summary>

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
result = client.members.with_raw_response.delete_members2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMembers2ErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.delete_members2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMembers2ErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[DeleteMembersResponse](amazon_detective/models/delete_members_response.py), [DeleteMembers2ErrorBody](amazon_detective/errors/delete_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteMembersResponse](amazon_detective/models/delete_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMembers2ErrorBody](amazon_detective/errors/delete_members2_error.py)</code>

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
<summary><code>def get_members2(*, body: GraphMembersGetRequest | GraphMembersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMembersResponse, GetMembers2ErrorBody]</code></summary>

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
result = client.members.with_raw_response.get_members2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembers2ErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.get_members2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembers2ErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[GetMembersResponse](amazon_detective/models/get_members_response.py), [GetMembers2ErrorBody](amazon_detective/errors/get_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMembersResponse](amazon_detective/models/get_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMembers2ErrorBody](amazon_detective/errors/get_members2_error.py)</code>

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
<summary><code>def list_members2(*, body: GraphMembersListRequest | GraphMembersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMembersResponse, ListMembers2ErrorBody]</code></summary>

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
result = client.members.with_raw_response.list_members2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembers2ErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.list_members2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembers2ErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[ListMembersResponse](amazon_detective/models/list_members_response.py), [ListMembers2ErrorBody](amazon_detective/errors/list_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMembersResponse](amazon_detective/models/list_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMembers2ErrorBody](amazon_detective/errors/list_members2_error.py)</code>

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
<summary><code>def start_monitoring_member2(*, body: GraphMemberMonitoringstateRequest | GraphMemberMonitoringstateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, StartMonitoringMember2ErrorBody]</code></summary>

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
result = client.members.with_raw_response.start_monitoring_member2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMonitoringMember2ErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.start_monitoring_member2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMonitoringMember2ErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [StartMonitoringMember2ErrorBody](amazon_detective/errors/start_monitoring_member2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[StartMonitoringMember2ErrorBody](amazon_detective/errors/start_monitoring_member2_error.py)</code>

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
<summary><code>def describe_organization_configuration(*, body: OrgsDescribeOrganizationConfigurationRequest | OrgsDescribeOrganizationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]</code></summary>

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
result = client.organizations.with_raw_response.describe_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigurationErrorBody
```

**Async**

```python
result = await async_client.organizations.with_raw_response.describe_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[DescribeOrganizationConfigurationResponse](amazon_detective/models/describe_organization_configuration_response.py), [DescribeOrganizationConfigurationErrorBody](amazon_detective/errors/describe_organization_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeOrganizationConfigurationResponse](amazon_detective/models/describe_organization_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeOrganizationConfigurationErrorBody](amazon_detective/errors/describe_organization_configuration_error.py)</code>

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
<summary><code>def disable_organization_admin_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DisableOrganizationAdminAccountErrorBody]</code></summary>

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
result = client.organizations.with_raw_response.disable_organization_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOrganizationAdminAccountErrorBody
```

**Async**

```python
result = await async_client.organizations.with_raw_response.disable_organization_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOrganizationAdminAccountErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [DisableOrganizationAdminAccountErrorBody](amazon_detective/errors/disable_organization_admin_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DisableOrganizationAdminAccountErrorBody](amazon_detective/errors/disable_organization_admin_account_error.py)</code>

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
<summary><code>def enable_organization_admin_account(*, body: OrgsEnableAdminAccountRequest | OrgsEnableAdminAccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, EnableOrganizationAdminAccountErrorBody]</code></summary>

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
result = client.organizations.with_raw_response.enable_organization_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOrganizationAdminAccountErrorBody
```

**Async**

```python
result = await async_client.organizations.with_raw_response.enable_organization_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOrganizationAdminAccountErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [EnableOrganizationAdminAccountErrorBody](amazon_detective/errors/enable_organization_admin_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[EnableOrganizationAdminAccountErrorBody](amazon_detective/errors/enable_organization_admin_account_error.py)</code>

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
<summary><code>def list_organization_admin_accounts(*, body: OrgsAdminAccountslistRequest | OrgsAdminAccountslistRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]</code></summary>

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
result = client.organizations.with_raw_response.list_organization_admin_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOrganizationAdminAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOrganizationAdminAccountsErrorBody
```

**Async**

```python
result = await async_client.organizations.with_raw_response.list_organization_admin_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOrganizationAdminAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOrganizationAdminAccountsErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[ListOrganizationAdminAccountsResponse](amazon_detective/models/list_organization_admin_accounts_response.py), [ListOrganizationAdminAccountsErrorBody](amazon_detective/errors/list_organization_admin_accounts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListOrganizationAdminAccountsResponse](amazon_detective/models/list_organization_admin_accounts_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListOrganizationAdminAccountsErrorBody](amazon_detective/errors/list_organization_admin_accounts_error.py)</code>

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
<summary><code>def update_organization_configuration(*, body: OrgsUpdateOrganizationConfigurationRequest | OrgsUpdateOrganizationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateOrganizationConfigurationErrorBody]</code></summary>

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
result = client.organizations.with_raw_response.update_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrganizationConfigurationErrorBody
```

**Async**

```python
result = await async_client.organizations.with_raw_response.update_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrganizationConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;str, [UpdateOrganizationConfigurationErrorBody](amazon_detective/errors/update_organization_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateOrganizationConfigurationErrorBody](amazon_detective/errors/update_organization_configuration_error.py)</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;[ListTagsForResourceResponse](amazon_detective/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_detective/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_detective/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_detective/errors/list_tags_for_resource_error.py)</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_detective/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_detective/errors/tag_resource_error.py)</code>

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
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_detective/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_detective/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_detective/errors/untag_resource_error.py)</code>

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

