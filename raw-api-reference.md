# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCodeartifactClient](amazon_codeartifact/client.py)

## AuthorizationToken

> Source: [AuthorizationToken](amazon_codeartifact/apis/authorization_token.py)

<details>
<summary><code>def get_authorization_token(domain: str, *, domain_owner: str | None = None, duration: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAuthorizationTokenResult, GetAuthorizationTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a temporary authorization token for accessing repositories in the domain. This API requires the codeartifact:GetAuthorizationToken and sts:GetServiceBearerToken permissions. For more information about authorization tokens, see CodeArtifact authentication and tokens. CodeArtifact authorization tokens are valid for a period of 12 hours when created with the login command. You can call login periodically to refresh the token. When you create an authorization token with the GetAuthorizationToken API, you can set a custom authorization period, up to a maximum of 12 hours, with the durationSeconds parameter. The authorization period begins after login or GetAuthorizationToken is called. If login or GetAuthorizationToken is called while assuming a role, the token lifetime is independent of the maximum session duration of the role. For example, if you call sts assume-role and specify a session duration of 15 minutes, then generate a CodeArtifact authorization token, the token will be valid for the full authorization period even though this is longer than the 15-minute session duration. See Using IAM Roles for more information on controlling session duration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorization_token.with_raw_response.get_authorization_token("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAuthorizationTokenResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizationTokenErrorBody
```

**Async**

```python
result = await async_client.authorization_token.with_raw_response.get_authorization_token("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAuthorizationTokenResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizationTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that is in scope for the generated authorization token. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>duration</code> | <code>int \| None</code> | The time, in seconds, that the generated authorization token is valid. Valid values are 0 and any number between 900 (15 minutes) and 43200 (12 hours). A value of 0 will set the expiration of the authorization token to the same expiration of the user's role's temporary credentials.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetAuthorizationTokenResult](amazon_codeartifact/models/get_authorization_token_result.py), [GetAuthorizationTokenErrorBody](amazon_codeartifact/errors/get_authorization_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAuthorizationTokenResult](amazon_codeartifact/models/get_authorization_token_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAuthorizationTokenErrorBody](amazon_codeartifact/errors/get_authorization_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Domain

> Source: [Domain](amazon_codeartifact/apis/domain.py)

<details>
<summary><code>def create_domain(domain: str, *, body: V1DomainRequest | V1DomainRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDomainResult, CreateDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a domain. CodeArtifact domains make it easier to manage multiple repositories across an organization. You can use a domain to apply permissions across many repositories owned by different Amazon Web Services accounts. An asset is stored only once in a domain, even if it's in multiple repositories. Although you can have multiple domains, we recommend a single production domain that contains all published artifacts so that your development teams can find and share packages. You can use a second pre-production domain to test changes to the production domain configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.create_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.create_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain to create. All domain names in an Amazon Web Services Region that are in the same Amazon Web Services account must be unique. The domain name is used as the prefix in DNS hostnames. Do not use sensitive information in a domain name because it is publicly discoverable. |
| <code>body</code> | <code>[V1DomainRequest](amazon_codeartifact/models/v1_domain_request.py) \| [V1DomainRequestDict](amazon_codeartifact/models/v1_domain_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[CreateDomainResult](amazon_codeartifact/models/create_domain_result.py), [CreateDomainErrorBody](amazon_codeartifact/errors/create_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDomainResult](amazon_codeartifact/models/create_domain_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomainErrorBody](amazon_codeartifact/errors/create_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDomainResult, DeleteDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a domain. You cannot delete a domain that contains repositories. If you want to delete a domain with repositories, first delete its repositories.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.delete_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.delete_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain to delete. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeleteDomainResult](amazon_codeartifact/models/delete_domain_result.py), [DeleteDomainErrorBody](amazon_codeartifact/errors/delete_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDomainResult](amazon_codeartifact/models/delete_domain_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainErrorBody](amazon_codeartifact/errors/delete_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain_permissions_policy(domain: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDomainPermissionsPolicyResult, DeleteDomainPermissionsPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the resource policy set on a domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.delete_domain_permissions_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainPermissionsPolicyErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.delete_domain_permissions_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainPermissionsPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain associated with the resource policy to be deleted. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>policy_revision</code> | <code>str \| None</code> | The current revision of the resource policy to be deleted. This revision is used for optimistic locking, which prevents others from overwriting your changes to the domain's resource policy.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeleteDomainPermissionsPolicyResult](amazon_codeartifact/models/delete_domain_permissions_policy_result.py), [DeleteDomainPermissionsPolicyErrorBody](amazon_codeartifact/errors/delete_domain_permissions_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDomainPermissionsPolicyResult](amazon_codeartifact/models/delete_domain_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainPermissionsPolicyErrorBody](amazon_codeartifact/errors/delete_domain_permissions_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainResult, DescribeDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a DomainDescription object that contains information about the requested domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.describe_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.describe_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | A string that specifies the name of the requested domain. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DescribeDomainResult](amazon_codeartifact/models/describe_domain_result.py), [DescribeDomainErrorBody](amazon_codeartifact/errors/describe_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainResult](amazon_codeartifact/models/describe_domain_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainErrorBody](amazon_codeartifact/errors/describe_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain_permissions_policy(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDomainPermissionsPolicyResult, GetDomainPermissionsPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the resource policy attached to the specified domain. The policy is a resource-based policy, not an identity-based policy. For more information, see Identity-based policies and resource-based policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.get_domain_permissions_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainPermissionsPolicyErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.get_domain_permissions_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainPermissionsPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain to which the resource policy is attached. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetDomainPermissionsPolicyResult](amazon_codeartifact/models/get_domain_permissions_policy_result.py), [GetDomainPermissionsPolicyErrorBody](amazon_codeartifact/errors/get_domain_permissions_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDomainPermissionsPolicyResult](amazon_codeartifact/models/get_domain_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainPermissionsPolicyErrorBody](amazon_codeartifact/errors/get_domain_permissions_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_repositories_in_domain(domain: str, *, domain_owner: str | None = None, administrator_account: str | None = None, repository_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRepositoriesInDomainResult, ListRepositoriesInDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository in the specified domain and that matches the input parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.list_repositories_in_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRepositoriesInDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRepositoriesInDomainErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.list_repositories_in_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRepositoriesInDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRepositoriesInDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the returned list of repositories. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>administrator_account</code> | <code>str \| None</code> | Filter the list of repositories to only include those that are managed by the Amazon Web Services account ID.<br>**Default**: <code>None</code> |
| <code>repository_prefix</code> | <code>str \| None</code> | A prefix used to filter returned repositories. Only repositories with names that start with repositoryPrefix are returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListRepositoriesInDomainResult](amazon_codeartifact/models/list_repositories_in_domain_result.py), [ListRepositoriesInDomainErrorBody](amazon_codeartifact/errors/list_repositories_in_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRepositoriesInDomainResult](amazon_codeartifact/models/list_repositories_in_domain_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRepositoriesInDomainErrorBody](amazon_codeartifact/errors/list_repositories_in_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_domain_permissions_policy(*, body: V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutDomainPermissionsPolicyResult, PutDomainPermissionsPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets a resource policy on a domain that specifies permissions to access it. When you call PutDomainPermissionsPolicy, the resource policy on the domain is ignored when evaluting permissions. This ensures that the owner of a domain cannot lock themselves out of the domain, which would prevent them from being able to update the resource policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.put_domain_permissions_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDomainPermissionsPolicyErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.put_domain_permissions_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDomainPermissionsPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1DomainPermissionsPolicyRequest](amazon_codeartifact/models/v1_domain_permissions_policy_request.py) \| [V1DomainPermissionsPolicyRequestDict](amazon_codeartifact/models/v1_domain_permissions_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[PutDomainPermissionsPolicyResult](amazon_codeartifact/models/put_domain_permissions_policy_result.py), [PutDomainPermissionsPolicyErrorBody](amazon_codeartifact/errors/put_domain_permissions_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutDomainPermissionsPolicyResult](amazon_codeartifact/models/put_domain_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutDomainPermissionsPolicyErrorBody](amazon_codeartifact/errors/put_domain_permissions_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Domains

> Source: [Domains](amazon_codeartifact/apis/domains.py)

<details>
<summary><code>def create_domain2(domain: str, *, body: V1DomainRequest | V1DomainRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDomainResult, CreateDomain2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a domain. CodeArtifact domains make it easier to manage multiple repositories across an organization. You can use a domain to apply permissions across many repositories owned by different Amazon Web Services accounts. An asset is stored only once in a domain, even if it's in multiple repositories. Although you can have multiple domains, we recommend a single production domain that contains all published artifacts so that your development teams can find and share packages. You can use a second pre-production domain to test changes to the production domain configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.create_domain2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomain2ErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.create_domain2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomain2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain to create. All domain names in an Amazon Web Services Region that are in the same Amazon Web Services account must be unique. The domain name is used as the prefix in DNS hostnames. Do not use sensitive information in a domain name because it is publicly discoverable. |
| <code>body</code> | <code>[V1DomainRequest](amazon_codeartifact/models/v1_domain_request.py) \| [V1DomainRequestDict](amazon_codeartifact/models/v1_domain_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[CreateDomainResult](amazon_codeartifact/models/create_domain_result.py), [CreateDomain2ErrorBody](amazon_codeartifact/errors/create_domain2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDomainResult](amazon_codeartifact/models/create_domain_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomain2ErrorBody](amazon_codeartifact/errors/create_domain2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain2(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDomainResult, DeleteDomain2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a domain. You cannot delete a domain that contains repositories. If you want to delete a domain with repositories, first delete its repositories.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.delete_domain2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomain2ErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.delete_domain2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomain2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain to delete. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeleteDomainResult](amazon_codeartifact/models/delete_domain_result.py), [DeleteDomain2ErrorBody](amazon_codeartifact/errors/delete_domain2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDomainResult](amazon_codeartifact/models/delete_domain_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomain2ErrorBody](amazon_codeartifact/errors/delete_domain2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain_permissions_policy2(domain: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDomainPermissionsPolicyResult, DeleteDomainPermissionsPolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the resource policy set on a domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.delete_domain_permissions_policy2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainPermissionsPolicy2ErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.delete_domain_permissions_policy2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainPermissionsPolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain associated with the resource policy to be deleted. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>policy_revision</code> | <code>str \| None</code> | The current revision of the resource policy to be deleted. This revision is used for optimistic locking, which prevents others from overwriting your changes to the domain's resource policy.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeleteDomainPermissionsPolicyResult](amazon_codeartifact/models/delete_domain_permissions_policy_result.py), [DeleteDomainPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/delete_domain_permissions_policy2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDomainPermissionsPolicyResult](amazon_codeartifact/models/delete_domain_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/delete_domain_permissions_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain2(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainResult, DescribeDomain2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a DomainDescription object that contains information about the requested domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.describe_domain2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomain2ErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.describe_domain2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomain2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | A string that specifies the name of the requested domain. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DescribeDomainResult](amazon_codeartifact/models/describe_domain_result.py), [DescribeDomain2ErrorBody](amazon_codeartifact/errors/describe_domain2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainResult](amazon_codeartifact/models/describe_domain_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomain2ErrorBody](amazon_codeartifact/errors/describe_domain2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain_permissions_policy2(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDomainPermissionsPolicyResult, GetDomainPermissionsPolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the resource policy attached to the specified domain. The policy is a resource-based policy, not an identity-based policy. For more information, see Identity-based policies and resource-based policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.get_domain_permissions_policy2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainPermissionsPolicy2ErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.get_domain_permissions_policy2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainPermissionsPolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain to which the resource policy is attached. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetDomainPermissionsPolicyResult](amazon_codeartifact/models/get_domain_permissions_policy_result.py), [GetDomainPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/get_domain_permissions_policy2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDomainPermissionsPolicyResult](amazon_codeartifact/models/get_domain_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/get_domain_permissions_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domains(*, body: V1DomainsRequest | V1DomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDomainsResult, ListDomainsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of DomainSummary objects for all domains owned by the Amazon Web Services account that makes this call. Each returned DomainSummary object contains information about a domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.list_domains()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.list_domains()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1DomainsRequest](amazon_codeartifact/models/v1_domains_request.py) \| [V1DomainsRequestDict](amazon_codeartifact/models/v1_domains_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListDomainsResult](amazon_codeartifact/models/list_domains_result.py), [ListDomainsErrorBody](amazon_codeartifact/errors/list_domains_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDomainsResult](amazon_codeartifact/models/list_domains_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainsErrorBody](amazon_codeartifact/errors/list_domains_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_repositories_in_domain2(domain: str, *, domain_owner: str | None = None, administrator_account: str | None = None, repository_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRepositoriesInDomainResult, ListRepositoriesInDomain2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository in the specified domain and that matches the input parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.list_repositories_in_domain2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRepositoriesInDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRepositoriesInDomain2ErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.list_repositories_in_domain2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRepositoriesInDomainResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRepositoriesInDomain2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the returned list of repositories. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>administrator_account</code> | <code>str \| None</code> | Filter the list of repositories to only include those that are managed by the Amazon Web Services account ID.<br>**Default**: <code>None</code> |
| <code>repository_prefix</code> | <code>str \| None</code> | A prefix used to filter returned repositories. Only repositories with names that start with repositoryPrefix are returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListRepositoriesInDomainResult](amazon_codeartifact/models/list_repositories_in_domain_result.py), [ListRepositoriesInDomain2ErrorBody](amazon_codeartifact/errors/list_repositories_in_domain2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRepositoriesInDomainResult](amazon_codeartifact/models/list_repositories_in_domain_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRepositoriesInDomain2ErrorBody](amazon_codeartifact/errors/list_repositories_in_domain2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_domain_permissions_policy2(*, body: V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutDomainPermissionsPolicyResult, PutDomainPermissionsPolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets a resource policy on a domain that specifies permissions to access it. When you call PutDomainPermissionsPolicy, the resource policy on the domain is ignored when evaluting permissions. This ensures that the owner of a domain cannot lock themselves out of the domain, which would prevent them from being able to update the resource policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.put_domain_permissions_policy2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDomainPermissionsPolicy2ErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.put_domain_permissions_policy2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutDomainPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDomainPermissionsPolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1DomainPermissionsPolicyRequest](amazon_codeartifact/models/v1_domain_permissions_policy_request.py) \| [V1DomainPermissionsPolicyRequestDict](amazon_codeartifact/models/v1_domain_permissions_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[PutDomainPermissionsPolicyResult](amazon_codeartifact/models/put_domain_permissions_policy_result.py), [PutDomainPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/put_domain_permissions_policy2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutDomainPermissionsPolicyResult](amazon_codeartifact/models/put_domain_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutDomainPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/put_domain_permissions_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_codeartifact/apis/operations.py)

<details>
<summary><code>def get_associated_package_group(domain: str, format_: FormatGetAssociatedPackageGroupOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAssociatedPackageGroupResult, GetAssociatedPackageGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the most closely associated package group to the specified package. This API does not require that the package exist in any repository in the domain. As such, GetAssociatedPackageGroup can be used to see which package group's origin configuration applies to a package before that package is in a repository. This can be helpful to check if public packages are blocked without ingesting them. For information package group association and matching, see Package group definition syntax and matching behavior in the CodeArtifact User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_associated_package_group(
    "some example string", FormatGetAssociatedPackageGroup.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssociatedPackageGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssociatedPackageGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_associated_package_group(
    "some example string", FormatGetAssociatedPackageGroup.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssociatedPackageGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssociatedPackageGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the package from which to get the associated package group. |
| <code>format_</code> | <code>[FormatGetAssociatedPackageGroupOrStr](amazon_codeartifact/models/enums/format_get_associated_package_group.py)</code> | The format of the package from which to get the associated package group. |
| <code>package</code> | <code>str</code> | The package from which to get the associated package group. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package from which to get the associated package group. The package component that specifies its namespace depends on its type. For example: The namespace is required when getting associated package groups from packages of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a na<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetAssociatedPackageGroupResult](amazon_codeartifact/models/get_associated_package_group_result.py), [GetAssociatedPackageGroupErrorBody](amazon_codeartifact/errors/get_associated_package_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAssociatedPackageGroupResult](amazon_codeartifact/models/get_associated_package_group_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAssociatedPackageGroupErrorBody](amazon_codeartifact/errors/get_associated_package_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_allowed_repositories_for_group(domain: str, package_group: str, origin_restriction_type: OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAllowedRepositoriesForGroupResult, ListAllowedRepositoriesForGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the repositories in the added repositories list of the specified restriction type for a package group. For more information about restriction types and added repository lists, see Package group origin controls in the CodeArtifact User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_allowed_repositories_for_group(
    "some example string", "some example string", OriginRestrictionTypeListAllowedRepositoriesForGroup.EXTERNAL_UPSTREAM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAllowedRepositoriesForGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAllowedRepositoriesForGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_allowed_repositories_for_group(
    "some example string", "some example string", OriginRestrictionTypeListAllowedRepositoriesForGroup.EXTERNAL_UPSTREAM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAllowedRepositoriesForGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAllowedRepositoriesForGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the package group from which to list allowed repositories. |
| <code>package_group</code> | <code>str</code> | The pattern of the package group from which to list allowed repositories. |
| <code>origin_restriction_type</code> | <code>[OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr](amazon_codeartifact/models/enums/origin_restriction_type_list_allowed_repositories_for_group.py)</code> | The origin configuration restriction type of which to list allowed repositories. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListAllowedRepositoriesForGroupResult](amazon_codeartifact/models/list_allowed_repositories_for_group_result.py), [ListAllowedRepositoriesForGroupErrorBody](amazon_codeartifact/errors/list_allowed_repositories_for_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAllowedRepositoriesForGroupResult](amazon_codeartifact/models/list_allowed_repositories_for_group_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAllowedRepositoriesForGroupErrorBody](amazon_codeartifact/errors/list_allowed_repositories_for_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_associated_packages(domain: str, package_group: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, preview: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAssociatedPackagesResult, ListAssociatedPackagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of packages associated with the requested package group. For information package group association and matching, see Package group definition syntax and matching behavior in the CodeArtifact User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_associated_packages("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAssociatedPackagesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssociatedPackagesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_associated_packages(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAssociatedPackagesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssociatedPackagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the package group from which to list associated packages. |
| <code>package_group</code> | <code>str</code> | The pattern of the package group from which to list associated packages. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>preview</code> | <code>bool \| None</code> | When this flag is included, ListAssociatedPackages will return a list of packages that would be associated with a package group, even if it does not exist.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListAssociatedPackagesResult](amazon_codeartifact/models/list_associated_packages_result.py), [ListAssociatedPackagesErrorBody](amazon_codeartifact/errors/list_associated_packages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAssociatedPackagesResult](amazon_codeartifact/models/list_associated_packages_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAssociatedPackagesErrorBody](amazon_codeartifact/errors/list_associated_packages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_package_groups(domain: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, prefix: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackageGroupsResult, ListPackageGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of package groups in the requested domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_package_groups("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageGroupsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_package_groups("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The domain for which you want to list package groups. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>prefix</code> | <code>str \| None</code> | A prefix for which to search package groups. When included, ListPackageGroups will return only package groups with patterns that match the prefix.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListPackageGroupsResult](amazon_codeartifact/models/list_package_groups_result.py), [ListPackageGroupsErrorBody](amazon_codeartifact/errors/list_package_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackageGroupsResult](amazon_codeartifact/models/list_package_groups_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackageGroupsErrorBody](amazon_codeartifact/errors/list_package_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sub_package_groups(domain: str, package_group: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSubPackageGroupsResult, ListSubPackageGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of direct children of the specified package group. For information package group hierarchy, see Package group definition syntax and matching behavior in the CodeArtifact User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_sub_package_groups("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubPackageGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubPackageGroupsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_sub_package_groups(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubPackageGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubPackageGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain which contains the package group from which to list sub package groups. |
| <code>package_group</code> | <code>str</code> | The pattern of the package group from which to list sub package groups. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListSubPackageGroupsResult](amazon_codeartifact/models/list_sub_package_groups_result.py), [ListSubPackageGroupsErrorBody](amazon_codeartifact/errors/list_sub_package_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSubPackageGroupsResult](amazon_codeartifact/models/list_sub_package_groups_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSubPackageGroupsErrorBody](amazon_codeartifact/errors/list_sub_package_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_package_group_origin_configuration(domain: str, package_group: str, *, domain_owner: str | None = None, body: V1PackageGroupOriginConfigurationRequest | V1PackageGroupOriginConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePackageGroupOriginConfigurationResult, UpdatePackageGroupOriginConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the package origin configuration for a package group. The package origin configuration determines how new versions of a package can be added to a repository. You can allow or block direct publishing of new package versions, or ingestion and retaining of new package versions from an external connection or upstream source. For more information about package group origin controls and configuration, see Package group origin controls in the CodeArtifact User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_package_group_origin_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageGroupOriginConfigurationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageGroupOriginConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_package_group_origin_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageGroupOriginConfigurationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageGroupOriginConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain which contains the package group for which to update the origin configuration. |
| <code>package_group</code> | <code>str</code> | The pattern of the package group for which to update the origin configuration. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageGroupOriginConfigurationRequest](amazon_codeartifact/models/v1_package_group_origin_configuration_request.py) \| [V1PackageGroupOriginConfigurationRequestDict](amazon_codeartifact/models/v1_package_group_origin_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[UpdatePackageGroupOriginConfigurationResult](amazon_codeartifact/models/update_package_group_origin_configuration_result.py), [UpdatePackageGroupOriginConfigurationErrorBody](amazon_codeartifact/errors/update_package_group_origin_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePackageGroupOriginConfigurationResult](amazon_codeartifact/models/update_package_group_origin_configuration_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePackageGroupOriginConfigurationErrorBody](amazon_codeartifact/errors/update_package_group_origin_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Package

> Source: [Package](amazon_codeartifact/apis/package.py)

<details>
<summary><code>def copy_package_versions(domain: str, source_repository: str, destination_repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CopyPackageVersionsResult, CopyPackageVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies package versions from one repository to another repository in the same domain. You must specify versions or versionRevisions. You cannot specify both.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.copy_package_versions(
    "some example string", "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CopyPackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyPackageVersionsErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.copy_package_versions(
    "some example string", "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CopyPackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyPackageVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the source and destination repositories. |
| <code>source_repository</code> | <code>str</code> | The name of the repository that contains the package versions to be copied. |
| <code>destination_repository</code> | <code>str</code> | The name of the repository into which package versions are copied. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the package versions to be copied. |
| <code>package</code> | <code>str</code> | The name of the package that contains the versions to be copied. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package versions to be copied. The package component that specifies its namespace depends on its type. For example: The namespace is required when copying package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageVersionsCopyRequest](amazon_codeartifact/models/v1_package_versions_copy_request.py) \| [V1PackageVersionsCopyRequestDict](amazon_codeartifact/models/v1_package_versions_copy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[CopyPackageVersionsResult](amazon_codeartifact/models/copy_package_versions_result.py), [CopyPackageVersionsErrorBody](amazon_codeartifact/errors/copy_package_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CopyPackageVersionsResult](amazon_codeartifact/models/copy_package_versions_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CopyPackageVersionsErrorBody](amazon_codeartifact/errors/copy_package_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_package(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePackageResult, DeletePackageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a package and all associated package versions. A deleted package cannot be restored. To delete one or more package versions, use the DeletePackageVersions API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.delete_package(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackageErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.delete_package(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the package to delete. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package to delete. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the requested package to delete. |
| <code>package</code> | <code>str</code> | The name of the package to delete. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package to delete. The package component that specifies its namespace depends on its type. For example: The namespace is required when deleting packages of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeletePackageResult](amazon_codeartifact/models/delete_package_result.py), [DeletePackageErrorBody](amazon_codeartifact/errors/delete_package_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePackageResult](amazon_codeartifact/models/delete_package_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePackageErrorBody](amazon_codeartifact/errors/delete_package_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_package_versions(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePackageVersionsResult, DeletePackageVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes one or more versions of a package. A deleted package version cannot be restored in your repository. If you want to remove a package version from your repository and be able to restore it later, set its status to Archived. Archived packages cannot be downloaded from a repository and don't show up with list package APIs (for example, ListPackageVersions), but you can restore them using UpdatePackageVersionsStatus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.delete_package_versions(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackageVersionsErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.delete_package_versions(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackageVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the package to delete. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package versions to delete. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the package versions to delete. |
| <code>package</code> | <code>str</code> | The name of the package with the versions to delete. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package versions to be deleted. The package component that specifies its namespace depends on its type. For example: The namespace is required when deleting package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageVersionsDeleteRequest](amazon_codeartifact/models/v1_package_versions_delete_request.py) \| [V1PackageVersionsDeleteRequestDict](amazon_codeartifact/models/v1_package_versions_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeletePackageVersionsResult](amazon_codeartifact/models/delete_package_versions_result.py), [DeletePackageVersionsErrorBody](amazon_codeartifact/errors/delete_package_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePackageVersionsResult](amazon_codeartifact/models/delete_package_versions_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePackageVersionsErrorBody](amazon_codeartifact/errors/delete_package_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_package(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribePackageResult, DescribePackageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a PackageDescription object that contains information about the requested package.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.describe_package(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackageResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackageErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.describe_package(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackageResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the requested package. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the requested package. |
| <code>package</code> | <code>str</code> | The name of the requested package. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the requested package. The package component that specifies its namespace depends on its type. For example: The namespace is required when requesting packages of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DescribePackageResult](amazon_codeartifact/models/describe_package_result.py), [DescribePackageErrorBody](amazon_codeartifact/errors/describe_package_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribePackageResult](amazon_codeartifact/models/describe_package_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePackageErrorBody](amazon_codeartifact/errors/describe_package_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_package_version(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribePackageVersionResult, DescribePackageVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a PackageVersionDescription object that contains information about the requested package version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.describe_package_version(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackageVersionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackageVersionErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.describe_package_version(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackageVersionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackageVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package version. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package version. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the requested package version. |
| <code>package</code> | <code>str</code> | The name of the requested package version. |
| <code>version</code> | <code>str</code> | A string that contains the package version (for example, 3.5.2). |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the requested package version. The package component that specifies its namespace depends on its type. For example: The namespace is required when requesting package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DescribePackageVersionResult](amazon_codeartifact/models/describe_package_version_result.py), [DescribePackageVersionErrorBody](amazon_codeartifact/errors/describe_package_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribePackageVersionResult](amazon_codeartifact/models/describe_package_version_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePackageVersionErrorBody](amazon_codeartifact/errors/describe_package_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def dispose_package_versions(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisposePackageVersionsResult, DisposePackageVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the assets in package versions and sets the package versions' status to Disposed. A disposed package version cannot be restored in your repository because its assets are deleted. To view all disposed package versions in a repository, use ListPackageVersions and set the status parameter to Disposed. To view information about a disposed package version, use DescribePackageVersion.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.dispose_package_versions(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisposePackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisposePackageVersionsErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.dispose_package_versions(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisposePackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisposePackageVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository you want to dispose. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package versions you want to dispose. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of package versions you want to dispose. |
| <code>package</code> | <code>str</code> | The name of the package with the versions you want to dispose. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package versions to be disposed. The package component that specifies its namespace depends on its type. For example: The namespace is required when disposing package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageVersionsDisposeRequest](amazon_codeartifact/models/v1_package_versions_dispose_request.py) \| [V1PackageVersionsDisposeRequestDict](amazon_codeartifact/models/v1_package_versions_dispose_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DisposePackageVersionsResult](amazon_codeartifact/models/dispose_package_versions_result.py), [DisposePackageVersionsErrorBody](amazon_codeartifact/errors/dispose_package_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisposePackageVersionsResult](amazon_codeartifact/models/dispose_package_versions_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisposePackageVersionsErrorBody](amazon_codeartifact/errors/dispose_package_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_package_version_asset(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, *, domain_owner: str | None = None, namespace: str | None = None, revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPackageVersionAssetResult, GetPackageVersionAssetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an asset (or file) that is in a package. For example, for a Maven package version, use GetPackageVersionAsset to download a JAR file, a POM file, or any other assets in the package version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.get_package_version_asset(
    "some example string",
    "some example string",
    FormatVariantKdcpcj.NPM,
    "some example string",
    "some example string",
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionAssetResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionAssetErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.get_package_version_asset(
    "some example string",
    "some example string",
    FormatVariantKdcpcj.NPM,
    "some example string",
    "some example string",
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionAssetResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionAssetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package version with the requested asset. |
| <code>repository</code> | <code>str</code> | The repository that contains the package version with the requested asset. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the package version with the requested asset file. |
| <code>package</code> | <code>str</code> | The name of the package that contains the requested asset. |
| <code>version</code> | <code>str</code> | A string that contains the package version (for example, 3.5.2). |
| <code>asset</code> | <code>str</code> | The name of the requested asset. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version with the requested asset file. The package component that specifies its namespace depends on its type. For example: The namespace is required when requesting assets from package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>revision</code> | <code>str \| None</code> | The name of the package version revision that contains the requested asset.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetPackageVersionAssetResult](amazon_codeartifact/models/get_package_version_asset_result.py), [GetPackageVersionAssetErrorBody](amazon_codeartifact/errors/get_package_version_asset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPackageVersionAssetResult](amazon_codeartifact/models/get_package_version_asset_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPackageVersionAssetErrorBody](amazon_codeartifact/errors/get_package_version_asset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_package_version_readme(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPackageVersionReadmeResult, GetPackageVersionReadmeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the readme file or descriptive text for a package version. The returned text might contain formatting. For example, it might contain formatting for Markdown or reStructuredText.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.get_package_version_readme(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionReadmeResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionReadmeErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.get_package_version_readme(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionReadmeResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionReadmeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package version with the requested readme file. |
| <code>repository</code> | <code>str</code> | The repository that contains the package with the requested readme file. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the package version with the requested readme file. |
| <code>package</code> | <code>str</code> | The name of the package version that contains the requested readme file. |
| <code>version</code> | <code>str</code> | A string that contains the package version (for example, 3.5.2). |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version with the requested readme file. The package component that specifies its namespace depends on its type. For example: The namespace is required when requesting the readme from package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetPackageVersionReadmeResult](amazon_codeartifact/models/get_package_version_readme_result.py), [GetPackageVersionReadmeErrorBody](amazon_codeartifact/errors/get_package_version_readme_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPackageVersionReadmeResult](amazon_codeartifact/models/get_package_version_readme_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPackageVersionReadmeErrorBody](amazon_codeartifact/errors/get_package_version_readme_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_package_version_assets(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackageVersionAssetsResult, ListPackageVersionAssetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of AssetSummary objects for assets in a package version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.list_package_version_assets(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionAssetsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersionAssetsErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.list_package_version_assets(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionAssetsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersionAssetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository associated with the package version assets. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package that contains the requested package version assets. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the package that contains the requested package version assets. |
| <code>package</code> | <code>str</code> | The name of the package that contains the requested package version assets. |
| <code>version</code> | <code>str</code> | A string that contains the package version (for example, 3.5.2). |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version that contains the requested package version assets. The package component that specifies its namespace depends on its type. For example: The namespace is required requesting assets from package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a nam<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListPackageVersionAssetsResult](amazon_codeartifact/models/list_package_version_assets_result.py), [ListPackageVersionAssetsErrorBody](amazon_codeartifact/errors/list_package_version_assets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackageVersionAssetsResult](amazon_codeartifact/models/list_package_version_assets_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackageVersionAssetsErrorBody](amazon_codeartifact/errors/list_package_version_assets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_package_version_dependencies(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackageVersionDependenciesResult, ListPackageVersionDependenciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the direct dependencies for a package version. The dependencies are returned as PackageDependency objects. CodeArtifact extracts the dependencies for a package version from the metadata file for the package format (for example, the package.json file for npm packages and the pom.xml file for Maven). Any package version dependencies that are not listed in the configuration file are not returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.list_package_version_dependencies(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionDependenciesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersionDependenciesErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.list_package_version_dependencies(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionDependenciesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersionDependenciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the requested package version dependencies. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the requested package version. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the package with the requested dependencies. |
| <code>package</code> | <code>str</code> | The name of the package versions' package. |
| <code>version</code> | <code>str</code> | A string that contains the package version (for example, 3.5.2). |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version with the requested dependencies. The package component that specifies its namespace depends on its type. For example: The namespace is required when listing dependencies from package versions of the following formats: Maven The namespace of a Maven package version is its groupId. The namespace of an npm package version is its scope. Python and NuGet package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListPackageVersionDependenciesResult](amazon_codeartifact/models/list_package_version_dependencies_result.py), [ListPackageVersionDependenciesErrorBody](amazon_codeartifact/errors/list_package_version_dependencies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackageVersionDependenciesResult](amazon_codeartifact/models/list_package_version_dependencies_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackageVersionDependenciesErrorBody](amazon_codeartifact/errors/list_package_version_dependencies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_package_versions(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, status: StatusListPackageVersionsOrStr | None = None, sort_by: SortByOrStr | None = None, max_results: int | None = None, next_token: str | None = None, origin_type: OriginTypeListPackageVersionsOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackageVersionsResult, ListPackageVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of PackageVersionSummary objects for package versions in a repository that match the request parameters. Package versions of all statuses will be returned by default when calling list-package-versions with no --status parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.list_package_versions(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersionsErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.list_package_versions(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the requested package versions. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the requested package versions. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the package versions you want to list. |
| <code>package</code> | <code>str</code> | The name of the package for which you want to request package versions. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package that contains the requested package versions. The package component that specifies its namespace depends on its type. For example: The namespace is required when deleting package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListPackageVersionsOrStr](amazon_codeartifact/models/enums/status_list_package_versions.py) \| None</code> | A string that filters the requested package versions by status.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByOrStr](amazon_codeartifact/models/enums/sort_by.py) \| None</code> | How to sort the requested list of package versions.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>origin_type</code> | <code>[OriginTypeListPackageVersionsOrStr](amazon_codeartifact/models/enums/origin_type_list_package_versions.py) \| None</code> | The originType used to filter package versions. Only package versions with the provided originType will be returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListPackageVersionsResult](amazon_codeartifact/models/list_package_versions_result.py), [ListPackageVersionsErrorBody](amazon_codeartifact/errors/list_package_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackageVersionsResult](amazon_codeartifact/models/list_package_versions_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackageVersionsErrorBody](amazon_codeartifact/errors/list_package_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def publish_package_version(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, x_amz_content_sha256: str, *, domain_owner: str | None = None, namespace: str | None = None, unfinished: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PublishPackageVersionResult, PublishPackageVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new package version containing one or more assets (or files). The unfinished flag can be used to keep the package version in the Unfinished state until all of its assets have been uploaded (see Package version status in the CodeArtifact user guide). To set the package version’s status to Published, omit the unfinished flag when uploading the final asset, or set the status using UpdatePackageVersionStatus. Once a package version’s status is set to Published, it cannot change back to Unfinished. Only generic packages can be published using this API. For more information, see Using generic packages in the CodeArtifact User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.publish_package_version(
    "some example string",
    "some example string",
    FormatVariantKdcpcj.NPM,
    "some example string",
    "some example string",
    "some example string",
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PublishPackageVersionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishPackageVersionErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.publish_package_version(
    "some example string",
    "some example string",
    FormatVariantKdcpcj.NPM,
    "some example string",
    "some example string",
    "some example string",
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PublishPackageVersionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishPackageVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package version to publish. |
| <code>repository</code> | <code>str</code> | The name of the repository that the package version will be published to. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the package version with the requested asset file. The only supported value is generic. |
| <code>package</code> | <code>str</code> | The name of the package version to publish. |
| <code>version</code> | <code>str</code> | The package version to publish (for example, 3.5.2). |
| <code>asset</code> | <code>str</code> | The name of the asset to publish. Asset names can include Unicode letters and numbers, and the following special characters: ~ ! @ ^ & ( ) - ` _ + [ ] { } ; , . ` |
| <code>x_amz_content_sha256</code> | <code>str</code> | The SHA256 hash of the assetContent to publish. This value must be calculated by the caller and provided with the request (see Publishing a generic package in the CodeArtifact User Guide). This value is used as an integrity check to verify that the assetContent has not changed after it was originally sent. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the AWS account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version to publish.<br>**Default**: <code>None</code> |
| <code>unfinished</code> | <code>bool \| None</code> | Specifies whether the package version should remain in the unfinished state. If omitted, the package version status will be set to Published (see Package version status in the CodeArtifact User Guide). Valid values: unfinished<br>**Default**: <code>None</code> |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[PublishPackageVersionResult](amazon_codeartifact/models/publish_package_version_result.py), [PublishPackageVersionErrorBody](amazon_codeartifact/errors/publish_package_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PublishPackageVersionResult](amazon_codeartifact/models/publish_package_version_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[PublishPackageVersionErrorBody](amazon_codeartifact/errors/publish_package_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_package_origin_configuration(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageRequest | V1PackageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutPackageOriginConfigurationResult, PutPackageOriginConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the package origin configuration for a package. The package origin configuration determines how new versions of a package can be added to a repository. You can allow or block direct publishing of new package versions, or ingestion and retaining of new package versions from an external connection or upstream source. For more information about package origin controls and configuration, see Editing package origin controls in the CodeArtifact User Guide. PutPackageOriginConfiguration can be called on a package that doesn't yet exist in the repository. When called on a package that does not exist, a package is created in the repository with no versions and the requested restrictions are set on the package. This can be used to preemptively block ingesting or retaining any versions from external connections or upstream repositories, or to block publishing any versions of the package into the repository before connecting any package managers or publishers to the repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.put_package_origin_configuration(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutPackageOriginConfigurationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPackageOriginConfigurationErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.put_package_origin_configuration(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutPackageOriginConfigurationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPackageOriginConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the package to be updated. |
| <code>package</code> | <code>str</code> | The name of the package to be updated. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package to be updated. The package component that specifies its namespace depends on its type. For example: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageRequest](amazon_codeartifact/models/v1_package_request.py) \| [V1PackageRequestDict](amazon_codeartifact/models/v1_package_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[PutPackageOriginConfigurationResult](amazon_codeartifact/models/put_package_origin_configuration_result.py), [PutPackageOriginConfigurationErrorBody](amazon_codeartifact/errors/put_package_origin_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutPackageOriginConfigurationResult](amazon_codeartifact/models/put_package_origin_configuration_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutPackageOriginConfigurationErrorBody](amazon_codeartifact/errors/put_package_origin_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_package_versions_status(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePackageVersionsStatusResult, UpdatePackageVersionsStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of one or more versions of a package. Using UpdatePackageVersionsStatus, you can update the status of package versions to Archived, Published, or Unlisted. To set the status of a package version to Disposed, use DisposePackageVersions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package.with_raw_response.update_package_versions_status(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageVersionsStatusResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageVersionsStatusErrorBody
```

**Async**

```python
result = await async_client.package.with_raw_response.update_package_versions_status(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageVersionsStatusResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageVersionsStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package versions with a status to be updated. |
| <code>repository</code> | <code>str</code> | The repository that contains the package versions with the status you want to update. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the package with the statuses to update. |
| <code>package</code> | <code>str</code> | The name of the package with the version statuses to update. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version to be updated. The package component that specifies its namespace depends on its type. For example: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageVersionsUpdateStatusRequest](amazon_codeartifact/models/v1_package_versions_update_status_request.py) \| [V1PackageVersionsUpdateStatusRequestDict](amazon_codeartifact/models/v1_package_versions_update_status_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[UpdatePackageVersionsStatusResult](amazon_codeartifact/models/update_package_versions_status_result.py), [UpdatePackageVersionsStatusErrorBody](amazon_codeartifact/errors/update_package_versions_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePackageVersionsStatusResult](amazon_codeartifact/models/update_package_versions_status_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePackageVersionsStatusErrorBody](amazon_codeartifact/errors/update_package_versions_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PackageGroup

> Source: [PackageGroup](amazon_codeartifact/apis/package_group.py)

<details>
<summary><code>def create_package_group(domain: str, *, domain_owner: str | None = None, body: V1PackageGroupRequest | V1PackageGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePackageGroupResult, CreatePackageGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a package group. For more information about creating package groups, including example CLI commands, see Create a package group in the CodeArtifact User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package_group.with_raw_response.create_package_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePackageGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePackageGroupErrorBody
```

**Async**

```python
result = await async_client.package_group.with_raw_response.create_package_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePackageGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePackageGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain in which you want to create a package group. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageGroupRequest](amazon_codeartifact/models/v1_package_group_request.py) \| [V1PackageGroupRequestDict](amazon_codeartifact/models/v1_package_group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[CreatePackageGroupResult](amazon_codeartifact/models/create_package_group_result.py), [CreatePackageGroupErrorBody](amazon_codeartifact/errors/create_package_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePackageGroupResult](amazon_codeartifact/models/create_package_group_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePackageGroupErrorBody](amazon_codeartifact/errors/create_package_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_package_group(domain: str, package_group: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePackageGroupResult, DeletePackageGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a package group. Deleting a package group does not delete packages or package versions associated with the package group. When a package group is deleted, the direct child package groups will become children of the package group's direct parent package group. Therefore, if any of the child groups are inheriting any settings from the parent, those settings could change.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package_group.with_raw_response.delete_package_group("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackageGroupErrorBody
```

**Async**

```python
result = await async_client.package_group.with_raw_response.delete_package_group(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackageGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The domain that contains the package group to be deleted. |
| <code>package_group</code> | <code>str</code> | The pattern of the package group to be deleted. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeletePackageGroupResult](amazon_codeartifact/models/delete_package_group_result.py), [DeletePackageGroupErrorBody](amazon_codeartifact/errors/delete_package_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePackageGroupResult](amazon_codeartifact/models/delete_package_group_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePackageGroupErrorBody](amazon_codeartifact/errors/delete_package_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_package_group(domain: str, package_group: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribePackageGroupResult, DescribePackageGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a PackageGroupDescription object that contains information about the requested package group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package_group.with_raw_response.describe_package_group("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackageGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackageGroupErrorBody
```

**Async**

```python
result = await async_client.package_group.with_raw_response.describe_package_group(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackageGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackageGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the package group. |
| <code>package_group</code> | <code>str</code> | The pattern of the requested package group. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DescribePackageGroupResult](amazon_codeartifact/models/describe_package_group_result.py), [DescribePackageGroupErrorBody](amazon_codeartifact/errors/describe_package_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribePackageGroupResult](amazon_codeartifact/models/describe_package_group_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePackageGroupErrorBody](amazon_codeartifact/errors/describe_package_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_package_groups2(domain: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, prefix: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackageGroupsResult, ListPackageGroups2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of package groups in the requested domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package_group.with_raw_response.list_package_groups2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageGroups2ErrorBody
```

**Async**

```python
result = await async_client.package_group.with_raw_response.list_package_groups2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageGroups2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The domain for which you want to list package groups. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>prefix</code> | <code>str \| None</code> | A prefix for which to search package groups. When included, ListPackageGroups will return only package groups with patterns that match the prefix.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListPackageGroupsResult](amazon_codeartifact/models/list_package_groups_result.py), [ListPackageGroups2ErrorBody](amazon_codeartifact/errors/list_package_groups2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackageGroupsResult](amazon_codeartifact/models/list_package_groups_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackageGroups2ErrorBody](amazon_codeartifact/errors/list_package_groups2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sub_package_groups2(domain: str, package_group: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSubPackageGroupsResult, ListSubPackageGroups2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of direct children of the specified package group. For information package group hierarchy, see Package group definition syntax and matching behavior in the CodeArtifact User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package_group.with_raw_response.list_sub_package_groups2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubPackageGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubPackageGroups2ErrorBody
```

**Async**

```python
result = await async_client.package_group.with_raw_response.list_sub_package_groups2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubPackageGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubPackageGroups2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain which contains the package group from which to list sub package groups. |
| <code>package_group</code> | <code>str</code> | The pattern of the package group from which to list sub package groups. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListSubPackageGroupsResult](amazon_codeartifact/models/list_sub_package_groups_result.py), [ListSubPackageGroups2ErrorBody](amazon_codeartifact/errors/list_sub_package_groups2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSubPackageGroupsResult](amazon_codeartifact/models/list_sub_package_groups_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSubPackageGroups2ErrorBody](amazon_codeartifact/errors/list_sub_package_groups2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_package_group(domain: str, *, domain_owner: str | None = None, body: V1PackageGroupRequestUpdatePackageGroup | V1PackageGroupRequestUpdatePackageGroupDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePackageGroupResult, UpdatePackageGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a package group. This API cannot be used to update a package group's origin configuration or pattern. To update a package group's origin configuration, use UpdatePackageGroupOriginConfiguration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.package_group.with_raw_response.update_package_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageGroupErrorBody
```

**Async**

```python
result = await async_client.package_group.with_raw_response.update_package_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain which contains the package group to be updated. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageGroupRequestUpdatePackageGroup](amazon_codeartifact/models/v1_package_group_request_update_package_group.py) \| [V1PackageGroupRequestUpdatePackageGroupDict](amazon_codeartifact/models/v1_package_group_request_update_package_group.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[UpdatePackageGroupResult](amazon_codeartifact/models/update_package_group_result.py), [UpdatePackageGroupErrorBody](amazon_codeartifact/errors/update_package_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePackageGroupResult](amazon_codeartifact/models/update_package_group_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePackageGroupErrorBody](amazon_codeartifact/errors/update_package_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Packages

> Source: [Packages](amazon_codeartifact/apis/packages.py)

<details>
<summary><code>def copy_package_versions2(domain: str, source_repository: str, destination_repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CopyPackageVersionsResult, CopyPackageVersions2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies package versions from one repository to another repository in the same domain. You must specify versions or versionRevisions. You cannot specify both.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.copy_package_versions2(
    "some example string", "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CopyPackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyPackageVersions2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.copy_package_versions2(
    "some example string", "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CopyPackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyPackageVersions2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the source and destination repositories. |
| <code>source_repository</code> | <code>str</code> | The name of the repository that contains the package versions to be copied. |
| <code>destination_repository</code> | <code>str</code> | The name of the repository into which package versions are copied. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the package versions to be copied. |
| <code>package</code> | <code>str</code> | The name of the package that contains the versions to be copied. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package versions to be copied. The package component that specifies its namespace depends on its type. For example: The namespace is required when copying package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageVersionsCopyRequest](amazon_codeartifact/models/v1_package_versions_copy_request.py) \| [V1PackageVersionsCopyRequestDict](amazon_codeartifact/models/v1_package_versions_copy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[CopyPackageVersionsResult](amazon_codeartifact/models/copy_package_versions_result.py), [CopyPackageVersions2ErrorBody](amazon_codeartifact/errors/copy_package_versions2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CopyPackageVersionsResult](amazon_codeartifact/models/copy_package_versions_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CopyPackageVersions2ErrorBody](amazon_codeartifact/errors/copy_package_versions2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_package2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePackageResult, DeletePackage2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a package and all associated package versions. A deleted package cannot be restored. To delete one or more package versions, use the DeletePackageVersions API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.delete_package2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackage2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.delete_package2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackage2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the package to delete. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package to delete. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the requested package to delete. |
| <code>package</code> | <code>str</code> | The name of the package to delete. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package to delete. The package component that specifies its namespace depends on its type. For example: The namespace is required when deleting packages of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeletePackageResult](amazon_codeartifact/models/delete_package_result.py), [DeletePackage2ErrorBody](amazon_codeartifact/errors/delete_package2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePackageResult](amazon_codeartifact/models/delete_package_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePackage2ErrorBody](amazon_codeartifact/errors/delete_package2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_package_versions2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePackageVersionsResult, DeletePackageVersions2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes one or more versions of a package. A deleted package version cannot be restored in your repository. If you want to remove a package version from your repository and be able to restore it later, set its status to Archived. Archived packages cannot be downloaded from a repository and don't show up with list package APIs (for example, ListPackageVersions), but you can restore them using UpdatePackageVersionsStatus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.delete_package_versions2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackageVersions2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.delete_package_versions2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackageVersions2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the package to delete. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package versions to delete. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the package versions to delete. |
| <code>package</code> | <code>str</code> | The name of the package with the versions to delete. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package versions to be deleted. The package component that specifies its namespace depends on its type. For example: The namespace is required when deleting package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageVersionsDeleteRequest](amazon_codeartifact/models/v1_package_versions_delete_request.py) \| [V1PackageVersionsDeleteRequestDict](amazon_codeartifact/models/v1_package_versions_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeletePackageVersionsResult](amazon_codeartifact/models/delete_package_versions_result.py), [DeletePackageVersions2ErrorBody](amazon_codeartifact/errors/delete_package_versions2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePackageVersionsResult](amazon_codeartifact/models/delete_package_versions_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePackageVersions2ErrorBody](amazon_codeartifact/errors/delete_package_versions2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_package2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribePackageResult, DescribePackage2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a PackageDescription object that contains information about the requested package.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.describe_package2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackageResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackage2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.describe_package2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackageResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackage2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the requested package. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the requested package. |
| <code>package</code> | <code>str</code> | The name of the requested package. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the requested package. The package component that specifies its namespace depends on its type. For example: The namespace is required when requesting packages of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DescribePackageResult](amazon_codeartifact/models/describe_package_result.py), [DescribePackage2ErrorBody](amazon_codeartifact/errors/describe_package2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribePackageResult](amazon_codeartifact/models/describe_package_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePackage2ErrorBody](amazon_codeartifact/errors/describe_package2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_package_version2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribePackageVersionResult, DescribePackageVersion2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a PackageVersionDescription object that contains information about the requested package version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.describe_package_version2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackageVersionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackageVersion2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.describe_package_version2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackageVersionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackageVersion2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package version. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package version. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the requested package version. |
| <code>package</code> | <code>str</code> | The name of the requested package version. |
| <code>version</code> | <code>str</code> | A string that contains the package version (for example, 3.5.2). |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the requested package version. The package component that specifies its namespace depends on its type. For example: The namespace is required when requesting package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DescribePackageVersionResult](amazon_codeartifact/models/describe_package_version_result.py), [DescribePackageVersion2ErrorBody](amazon_codeartifact/errors/describe_package_version2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribePackageVersionResult](amazon_codeartifact/models/describe_package_version_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePackageVersion2ErrorBody](amazon_codeartifact/errors/describe_package_version2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def dispose_package_versions2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisposePackageVersionsResult, DisposePackageVersions2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the assets in package versions and sets the package versions' status to Disposed. A disposed package version cannot be restored in your repository because its assets are deleted. To view all disposed package versions in a repository, use ListPackageVersions and set the status parameter to Disposed. To view information about a disposed package version, use DescribePackageVersion.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.dispose_package_versions2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisposePackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisposePackageVersions2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.dispose_package_versions2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisposePackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisposePackageVersions2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository you want to dispose. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package versions you want to dispose. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of package versions you want to dispose. |
| <code>package</code> | <code>str</code> | The name of the package with the versions you want to dispose. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package versions to be disposed. The package component that specifies its namespace depends on its type. For example: The namespace is required when disposing package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageVersionsDisposeRequest](amazon_codeartifact/models/v1_package_versions_dispose_request.py) \| [V1PackageVersionsDisposeRequestDict](amazon_codeartifact/models/v1_package_versions_dispose_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DisposePackageVersionsResult](amazon_codeartifact/models/dispose_package_versions_result.py), [DisposePackageVersions2ErrorBody](amazon_codeartifact/errors/dispose_package_versions2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisposePackageVersionsResult](amazon_codeartifact/models/dispose_package_versions_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisposePackageVersions2ErrorBody](amazon_codeartifact/errors/dispose_package_versions2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_package_version_asset2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, *, domain_owner: str | None = None, namespace: str | None = None, revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPackageVersionAssetResult, GetPackageVersionAsset2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an asset (or file) that is in a package. For example, for a Maven package version, use GetPackageVersionAsset to download a JAR file, a POM file, or any other assets in the package version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.get_package_version_asset2(
    "some example string",
    "some example string",
    FormatVariantKdcpcj.NPM,
    "some example string",
    "some example string",
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionAssetResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionAsset2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.get_package_version_asset2(
    "some example string",
    "some example string",
    FormatVariantKdcpcj.NPM,
    "some example string",
    "some example string",
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionAssetResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionAsset2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package version with the requested asset. |
| <code>repository</code> | <code>str</code> | The repository that contains the package version with the requested asset. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the package version with the requested asset file. |
| <code>package</code> | <code>str</code> | The name of the package that contains the requested asset. |
| <code>version</code> | <code>str</code> | A string that contains the package version (for example, 3.5.2). |
| <code>asset</code> | <code>str</code> | The name of the requested asset. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version with the requested asset file. The package component that specifies its namespace depends on its type. For example: The namespace is required when requesting assets from package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>revision</code> | <code>str \| None</code> | The name of the package version revision that contains the requested asset.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetPackageVersionAssetResult](amazon_codeartifact/models/get_package_version_asset_result.py), [GetPackageVersionAsset2ErrorBody](amazon_codeartifact/errors/get_package_version_asset2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPackageVersionAssetResult](amazon_codeartifact/models/get_package_version_asset_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPackageVersionAsset2ErrorBody](amazon_codeartifact/errors/get_package_version_asset2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_package_version_readme2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPackageVersionReadmeResult, GetPackageVersionReadme2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the readme file or descriptive text for a package version. The returned text might contain formatting. For example, it might contain formatting for Markdown or reStructuredText.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.get_package_version_readme2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionReadmeResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionReadme2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.get_package_version_readme2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionReadmeResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionReadme2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package version with the requested readme file. |
| <code>repository</code> | <code>str</code> | The repository that contains the package with the requested readme file. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the package version with the requested readme file. |
| <code>package</code> | <code>str</code> | The name of the package version that contains the requested readme file. |
| <code>version</code> | <code>str</code> | A string that contains the package version (for example, 3.5.2). |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version with the requested readme file. The package component that specifies its namespace depends on its type. For example: The namespace is required when requesting the readme from package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetPackageVersionReadmeResult](amazon_codeartifact/models/get_package_version_readme_result.py), [GetPackageVersionReadme2ErrorBody](amazon_codeartifact/errors/get_package_version_readme2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPackageVersionReadmeResult](amazon_codeartifact/models/get_package_version_readme_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPackageVersionReadme2ErrorBody](amazon_codeartifact/errors/get_package_version_readme2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_package_version_assets2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackageVersionAssetsResult, ListPackageVersionAssets2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of AssetSummary objects for assets in a package version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.list_package_version_assets2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionAssetsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersionAssets2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.list_package_version_assets2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionAssetsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersionAssets2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository associated with the package version assets. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package that contains the requested package version assets. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the package that contains the requested package version assets. |
| <code>package</code> | <code>str</code> | The name of the package that contains the requested package version assets. |
| <code>version</code> | <code>str</code> | A string that contains the package version (for example, 3.5.2). |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version that contains the requested package version assets. The package component that specifies its namespace depends on its type. For example: The namespace is required requesting assets from package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a nam<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListPackageVersionAssetsResult](amazon_codeartifact/models/list_package_version_assets_result.py), [ListPackageVersionAssets2ErrorBody](amazon_codeartifact/errors/list_package_version_assets2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackageVersionAssetsResult](amazon_codeartifact/models/list_package_version_assets_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackageVersionAssets2ErrorBody](amazon_codeartifact/errors/list_package_version_assets2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_package_version_dependencies2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackageVersionDependenciesResult, ListPackageVersionDependencies2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the direct dependencies for a package version. The dependencies are returned as PackageDependency objects. CodeArtifact extracts the dependencies for a package version from the metadata file for the package format (for example, the package.json file for npm packages and the pom.xml file for Maven). Any package version dependencies that are not listed in the configuration file are not returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.list_package_version_dependencies2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionDependenciesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersionDependencies2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.list_package_version_dependencies2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionDependenciesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersionDependencies2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the requested package version dependencies. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the requested package version. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the package with the requested dependencies. |
| <code>package</code> | <code>str</code> | The name of the package versions' package. |
| <code>version</code> | <code>str</code> | A string that contains the package version (for example, 3.5.2). |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version with the requested dependencies. The package component that specifies its namespace depends on its type. For example: The namespace is required when listing dependencies from package versions of the following formats: Maven The namespace of a Maven package version is its groupId. The namespace of an npm package version is its scope. Python and NuGet package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListPackageVersionDependenciesResult](amazon_codeartifact/models/list_package_version_dependencies_result.py), [ListPackageVersionDependencies2ErrorBody](amazon_codeartifact/errors/list_package_version_dependencies2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackageVersionDependenciesResult](amazon_codeartifact/models/list_package_version_dependencies_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackageVersionDependencies2ErrorBody](amazon_codeartifact/errors/list_package_version_dependencies2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_package_versions2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, status: StatusListPackageVersionsOrStr | None = None, sort_by: SortByOrStr | None = None, max_results: int | None = None, next_token: str | None = None, origin_type: OriginTypeListPackageVersionsOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackageVersionsResult, ListPackageVersions2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of PackageVersionSummary objects for package versions in a repository that match the request parameters. Package versions of all statuses will be returned by default when calling list-package-versions with no --status parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.list_package_versions2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersions2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.list_package_versions2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackageVersionsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackageVersions2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the requested package versions. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the requested package versions. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | The format of the package versions you want to list. |
| <code>package</code> | <code>str</code> | The name of the package for which you want to request package versions. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package that contains the requested package versions. The package component that specifies its namespace depends on its type. For example: The namespace is required when deleting package versions of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListPackageVersionsOrStr](amazon_codeartifact/models/enums/status_list_package_versions.py) \| None</code> | A string that filters the requested package versions by status.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByOrStr](amazon_codeartifact/models/enums/sort_by.py) \| None</code> | How to sort the requested list of package versions.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>origin_type</code> | <code>[OriginTypeListPackageVersionsOrStr](amazon_codeartifact/models/enums/origin_type_list_package_versions.py) \| None</code> | The originType used to filter package versions. Only package versions with the provided originType will be returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListPackageVersionsResult](amazon_codeartifact/models/list_package_versions_result.py), [ListPackageVersions2ErrorBody](amazon_codeartifact/errors/list_package_versions2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackageVersionsResult](amazon_codeartifact/models/list_package_versions_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackageVersions2ErrorBody](amazon_codeartifact/errors/list_package_versions2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_packages(domain: str, repository: str, *, domain_owner: str | None = None, format_: FormatVariantKdcpcjOrStr | None = None, namespace: str | None = None, package_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, publish: PublishListPackagesOrStr | None = None, upstream: UpstreamListPackagesOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackagesResult, ListPackagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of PackageSummary objects for packages in a repository that match the request parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.list_packages("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackagesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackagesErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.list_packages("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackagesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the requested packages. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the requested packages. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py) \| None</code> | The format used to filter requested packages. Only packages from the provided format will be returned.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace prefix used to filter requested packages. Only packages with a namespace that starts with the provided string value are returned. Note that although this option is called --namespace and not --namespace-prefix, it has prefix-matching behavior. Each package format uses namespace as follows: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those format<br>**Default**: <code>None</code> |
| <code>package_prefix</code> | <code>str \| None</code> | A prefix used to filter requested packages. Only packages with names that start with packagePrefix are returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>publish</code> | <code>[PublishListPackagesOrStr](amazon_codeartifact/models/enums/publish_list_packages.py) \| None</code> | The value of the Publish package origin control restriction used to filter requested packages. Only packages with the provided restriction are returned. For more information, see PackageOriginRestrictions.<br>**Default**: <code>None</code> |
| <code>upstream</code> | <code>[UpstreamListPackagesOrStr](amazon_codeartifact/models/enums/upstream_list_packages.py) \| None</code> | The value of the Upstream package origin control restriction used to filter requested packages. Only packages with the provided restriction are returned. For more information, see PackageOriginRestrictions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListPackagesResult](amazon_codeartifact/models/list_packages_result.py), [ListPackagesErrorBody](amazon_codeartifact/errors/list_packages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackagesResult](amazon_codeartifact/models/list_packages_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackagesErrorBody](amazon_codeartifact/errors/list_packages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def publish_package_version2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, x_amz_content_sha256: str, *, domain_owner: str | None = None, namespace: str | None = None, unfinished: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PublishPackageVersionResult, PublishPackageVersion2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new package version containing one or more assets (or files). The unfinished flag can be used to keep the package version in the Unfinished state until all of its assets have been uploaded (see Package version status in the CodeArtifact user guide). To set the package version’s status to Published, omit the unfinished flag when uploading the final asset, or set the status using UpdatePackageVersionStatus. Once a package version’s status is set to Published, it cannot change back to Unfinished. Only generic packages can be published using this API. For more information, see Using generic packages in the CodeArtifact User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.publish_package_version2(
    "some example string",
    "some example string",
    FormatVariantKdcpcj.NPM,
    "some example string",
    "some example string",
    "some example string",
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PublishPackageVersionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishPackageVersion2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.publish_package_version2(
    "some example string",
    "some example string",
    FormatVariantKdcpcj.NPM,
    "some example string",
    "some example string",
    "some example string",
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PublishPackageVersionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishPackageVersion2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package version to publish. |
| <code>repository</code> | <code>str</code> | The name of the repository that the package version will be published to. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the package version with the requested asset file. The only supported value is generic. |
| <code>package</code> | <code>str</code> | The name of the package version to publish. |
| <code>version</code> | <code>str</code> | The package version to publish (for example, 3.5.2). |
| <code>asset</code> | <code>str</code> | The name of the asset to publish. Asset names can include Unicode letters and numbers, and the following special characters: ~ ! @ ^ & ( ) - ` _ + [ ] { } ; , . ` |
| <code>x_amz_content_sha256</code> | <code>str</code> | The SHA256 hash of the assetContent to publish. This value must be calculated by the caller and provided with the request (see Publishing a generic package in the CodeArtifact User Guide). This value is used as an integrity check to verify that the assetContent has not changed after it was originally sent. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the AWS account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version to publish.<br>**Default**: <code>None</code> |
| <code>unfinished</code> | <code>bool \| None</code> | Specifies whether the package version should remain in the unfinished state. If omitted, the package version status will be set to Published (see Package version status in the CodeArtifact User Guide). Valid values: unfinished<br>**Default**: <code>None</code> |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[PublishPackageVersionResult](amazon_codeartifact/models/publish_package_version_result.py), [PublishPackageVersion2ErrorBody](amazon_codeartifact/errors/publish_package_version2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PublishPackageVersionResult](amazon_codeartifact/models/publish_package_version_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[PublishPackageVersion2ErrorBody](amazon_codeartifact/errors/publish_package_version2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_package_origin_configuration2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageRequest | V1PackageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutPackageOriginConfigurationResult, PutPackageOriginConfiguration2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the package origin configuration for a package. The package origin configuration determines how new versions of a package can be added to a repository. You can allow or block direct publishing of new package versions, or ingestion and retaining of new package versions from an external connection or upstream source. For more information about package origin controls and configuration, see Editing package origin controls in the CodeArtifact User Guide. PutPackageOriginConfiguration can be called on a package that doesn't yet exist in the repository. When called on a package that does not exist, a package is created in the repository with no versions and the requested restrictions are set on the package. This can be used to preemptively block ingesting or retaining any versions from external connections or upstream repositories, or to block publishing any versions of the package into the repository before connecting any package managers or publishers to the repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.put_package_origin_configuration2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutPackageOriginConfigurationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPackageOriginConfiguration2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.put_package_origin_configuration2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutPackageOriginConfigurationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPackageOriginConfiguration2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package. |
| <code>repository</code> | <code>str</code> | The name of the repository that contains the package. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the package to be updated. |
| <code>package</code> | <code>str</code> | The name of the package to be updated. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package to be updated. The package component that specifies its namespace depends on its type. For example: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageRequest](amazon_codeartifact/models/v1_package_request.py) \| [V1PackageRequestDict](amazon_codeartifact/models/v1_package_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[PutPackageOriginConfigurationResult](amazon_codeartifact/models/put_package_origin_configuration_result.py), [PutPackageOriginConfiguration2ErrorBody](amazon_codeartifact/errors/put_package_origin_configuration2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutPackageOriginConfigurationResult](amazon_codeartifact/models/put_package_origin_configuration_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutPackageOriginConfiguration2ErrorBody](amazon_codeartifact/errors/put_package_origin_configuration2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_package_versions_status2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePackageVersionsStatusResult, UpdatePackageVersionsStatus2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of one or more versions of a package. Using UpdatePackageVersionsStatus, you can update the status of package versions to Archived, Published, or Unlisted. To set the status of a package version to Disposed, use DisposePackageVersions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.update_package_versions_status2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageVersionsStatusResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageVersionsStatus2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.update_package_versions_status2(
    "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageVersionsStatusResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageVersionsStatus2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository that contains the package versions with a status to be updated. |
| <code>repository</code> | <code>str</code> | The repository that contains the package versions with the status you want to update. |
| <code>format_</code> | <code>[FormatVariantKdcpcjOrStr](amazon_codeartifact/models/enums/format_variant_kdcpcj.py)</code> | A format that specifies the type of the package with the statuses to update. |
| <code>package</code> | <code>str</code> | The name of the package with the version statuses to update. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>namespace</code> | <code>str \| None</code> | The namespace of the package version to be updated. The package component that specifies its namespace depends on its type. For example: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1PackageVersionsUpdateStatusRequest](amazon_codeartifact/models/v1_package_versions_update_status_request.py) \| [V1PackageVersionsUpdateStatusRequestDict](amazon_codeartifact/models/v1_package_versions_update_status_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[UpdatePackageVersionsStatusResult](amazon_codeartifact/models/update_package_versions_status_result.py), [UpdatePackageVersionsStatus2ErrorBody](amazon_codeartifact/errors/update_package_versions_status2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePackageVersionsStatusResult](amazon_codeartifact/models/update_package_versions_status_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePackageVersionsStatus2ErrorBody](amazon_codeartifact/errors/update_package_versions_status2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Repositories

> Source: [Repositories](amazon_codeartifact/apis/repositories.py)

<details>
<summary><code>def associate_external_connection(domain: str, repository: str, external_connection: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateExternalConnectionResult, AssociateExternalConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an existing external connection to a repository. One external connection is allowed per repository. A repository can have one or more upstream repositories, or an external connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.associate_external_connection(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateExternalConnectionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateExternalConnectionErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.associate_external_connection(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateExternalConnectionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateExternalConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository. |
| <code>repository</code> | <code>str</code> | The name of the repository to which the external connection is added. |
| <code>external_connection</code> | <code>str</code> | The name of the external connection to add to the repository. The following values are supported: public:npmjs - for the npm public repository. public:nuget-org - for the NuGet Gallery. public:pypi - for the Python Package Index. public:maven-central - for Maven Central. public:maven-googleandroid - for the Google Android repository. public:maven-gradleplugins - for the Gradle plugins repository. public:maven-commonsware - for the CommonsWare Android repository. public:maven-clojars - for the Clojars repository. public:ruby-gems-org - for RubyGems.org. public:crates-io - for Crates.io. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[AssociateExternalConnectionResult](amazon_codeartifact/models/associate_external_connection_result.py), [AssociateExternalConnectionErrorBody](amazon_codeartifact/errors/associate_external_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateExternalConnectionResult](amazon_codeartifact/models/associate_external_connection_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateExternalConnectionErrorBody](amazon_codeartifact/errors/associate_external_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_repository(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryRequest | V1RepositoryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRepositoryResult, CreateRepositoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.create_repository("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRepositoryErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.create_repository(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the created repository. |
| <code>repository</code> | <code>str</code> | The name of the repository to create. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1RepositoryRequest](amazon_codeartifact/models/v1_repository_request.py) \| [V1RepositoryRequestDict](amazon_codeartifact/models/v1_repository_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[CreateRepositoryResult](amazon_codeartifact/models/create_repository_result.py), [CreateRepositoryErrorBody](amazon_codeartifact/errors/create_repository_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRepositoryResult](amazon_codeartifact/models/create_repository_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRepositoryErrorBody](amazon_codeartifact/errors/create_repository_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_repository(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteRepositoryResult, DeleteRepositoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.delete_repository("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.delete_repository(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository to delete. |
| <code>repository</code> | <code>str</code> | The name of the repository to delete. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeleteRepositoryResult](amazon_codeartifact/models/delete_repository_result.py), [DeleteRepositoryErrorBody](amazon_codeartifact/errors/delete_repository_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteRepositoryResult](amazon_codeartifact/models/delete_repository_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRepositoryErrorBody](amazon_codeartifact/errors/delete_repository_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_repository_permissions_policy(domain: str, repository: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteRepositoryPermissionsPolicyResult, DeleteRepositoryPermissionsPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the resource policy that is set on a repository. After a resource policy is deleted, the permissions allowed and denied by the deleted policy are removed. The effect of deleting a resource policy might not be immediate. Use DeleteRepositoryPermissionsPolicy with caution. After a policy is deleted, Amazon Web Services users, roles, and accounts lose permissions to perform the repository actions granted by the deleted policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.delete_repository_permissions_policy(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryPermissionsPolicyErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.delete_repository_permissions_policy(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryPermissionsPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository associated with the resource policy to be deleted. |
| <code>repository</code> | <code>str</code> | The name of the repository that is associated with the resource policy to be deleted |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>policy_revision</code> | <code>str \| None</code> | The revision of the repository's resource policy to be deleted. This revision is used for optimistic locking, which prevents others from accidentally overwriting your changes to the repository's resource policy.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeleteRepositoryPermissionsPolicyResult](amazon_codeartifact/models/delete_repository_permissions_policy_result.py), [DeleteRepositoryPermissionsPolicyErrorBody](amazon_codeartifact/errors/delete_repository_permissions_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteRepositoryPermissionsPolicyResult](amazon_codeartifact/models/delete_repository_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRepositoryPermissionsPolicyErrorBody](amazon_codeartifact/errors/delete_repository_permissions_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_repository(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeRepositoryResult, DescribeRepositoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a RepositoryDescription object that contains detailed information about the requested repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.describe_repository("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRepositoryErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.describe_repository(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository to describe. |
| <code>repository</code> | <code>str</code> | A string that specifies the name of the requested repository. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DescribeRepositoryResult](amazon_codeartifact/models/describe_repository_result.py), [DescribeRepositoryErrorBody](amazon_codeartifact/errors/describe_repository_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeRepositoryResult](amazon_codeartifact/models/describe_repository_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeRepositoryErrorBody](amazon_codeartifact/errors/describe_repository_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_external_connection(domain: str, repository: str, external_connection: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateExternalConnectionResult, DisassociateExternalConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an existing external connection from a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.disassociate_external_connection(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateExternalConnectionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateExternalConnectionErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.disassociate_external_connection(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateExternalConnectionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateExternalConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository from which to remove the external repository. |
| <code>repository</code> | <code>str</code> | The name of the repository from which the external connection will be removed. |
| <code>external_connection</code> | <code>str</code> | The name of the external connection to be removed from the repository. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DisassociateExternalConnectionResult](amazon_codeartifact/models/disassociate_external_connection_result.py), [DisassociateExternalConnectionErrorBody](amazon_codeartifact/errors/disassociate_external_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateExternalConnectionResult](amazon_codeartifact/models/disassociate_external_connection_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateExternalConnectionErrorBody](amazon_codeartifact/errors/disassociate_external_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_repository_endpoint(domain: str, repository: str, format_: FormatGetAssociatedPackageGroupOrStr, *, domain_owner: str | None = None, endpoint_type: EndpointTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRepositoryEndpointResult, GetRepositoryEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the endpoint of a repository for a specific package format. A repository has one endpoint for each package format: cargo generic maven npm nuget pypi ruby swift

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.get_repository_endpoint(
    "some example string", "some example string", FormatGetAssociatedPackageGroup.NPM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRepositoryEndpointResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryEndpointErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.get_repository_endpoint(
    "some example string", "some example string", FormatGetAssociatedPackageGroup.NPM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRepositoryEndpointResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository. |
| <code>repository</code> | <code>str</code> | The name of the repository. |
| <code>format_</code> | <code>[FormatGetAssociatedPackageGroupOrStr](amazon_codeartifact/models/enums/format_get_associated_package_group.py)</code> | Returns which endpoint of a repository to return. A repository has one endpoint for each package format. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain that contains the repository. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>endpoint_type</code> | <code>[EndpointTypeOrStr](amazon_codeartifact/models/enums/endpoint_type.py) \| None</code> | A string that specifies the type of endpoint.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetRepositoryEndpointResult](amazon_codeartifact/models/get_repository_endpoint_result.py), [GetRepositoryEndpointErrorBody](amazon_codeartifact/errors/get_repository_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRepositoryEndpointResult](amazon_codeartifact/models/get_repository_endpoint_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRepositoryEndpointErrorBody](amazon_codeartifact/errors/get_repository_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_repository_permissions_policy(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRepositoryPermissionsPolicyResult, GetRepositoryPermissionsPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the resource policy that is set on a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.get_repository_permissions_policy(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryPermissionsPolicyErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.get_repository_permissions_policy(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryPermissionsPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain containing the repository whose associated resource policy is to be retrieved. |
| <code>repository</code> | <code>str</code> | The name of the repository whose associated resource policy is to be retrieved. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetRepositoryPermissionsPolicyResult](amazon_codeartifact/models/get_repository_permissions_policy_result.py), [GetRepositoryPermissionsPolicyErrorBody](amazon_codeartifact/errors/get_repository_permissions_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRepositoryPermissionsPolicyResult](amazon_codeartifact/models/get_repository_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRepositoryPermissionsPolicyErrorBody](amazon_codeartifact/errors/get_repository_permissions_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_repositories(*, repository_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRepositoriesResult, ListRepositoriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository in the specified Amazon Web Services account and that matches the input parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.list_repositories()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRepositoriesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRepositoriesErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.list_repositories()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRepositoriesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRepositoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>repository_prefix</code> | <code>str \| None</code> | A prefix used to filter returned repositories. Only repositories with names that start with repositoryPrefix are returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListRepositoriesResult](amazon_codeartifact/models/list_repositories_result.py), [ListRepositoriesErrorBody](amazon_codeartifact/errors/list_repositories_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRepositoriesResult](amazon_codeartifact/models/list_repositories_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRepositoriesErrorBody](amazon_codeartifact/errors/list_repositories_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_repository_permissions_policy(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutRepositoryPermissionsPolicyResult, PutRepositoryPermissionsPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the resource policy on a repository that specifies permissions to access it. When you call PutRepositoryPermissionsPolicy, the resource policy on the repository is ignored when evaluting permissions. This ensures that the owner of a repository cannot lock themselves out of the repository, which would prevent them from being able to update the resource policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.put_repository_permissions_policy(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRepositoryPermissionsPolicyErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.put_repository_permissions_policy(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRepositoryPermissionsPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain containing the repository to set the resource policy on. |
| <code>repository</code> | <code>str</code> | The name of the repository to set the resource policy on. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1RepositoryPermissionsPolicyRequest](amazon_codeartifact/models/v1_repository_permissions_policy_request.py) \| [V1RepositoryPermissionsPolicyRequestDict](amazon_codeartifact/models/v1_repository_permissions_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[PutRepositoryPermissionsPolicyResult](amazon_codeartifact/models/put_repository_permissions_policy_result.py), [PutRepositoryPermissionsPolicyErrorBody](amazon_codeartifact/errors/put_repository_permissions_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutRepositoryPermissionsPolicyResult](amazon_codeartifact/models/put_repository_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutRepositoryPermissionsPolicyErrorBody](amazon_codeartifact/errors/put_repository_permissions_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_repository(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRepositoryResult, UpdateRepositoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update the properties of a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repositories.with_raw_response.update_repository("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRepositoryErrorBody
```

**Async**

```python
result = await async_client.repositories.with_raw_response.update_repository(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain associated with the repository to update. |
| <code>repository</code> | <code>str</code> | The name of the repository to update. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1RepositoryRequestUpdateRepository](amazon_codeartifact/models/v1_repository_request_update_repository.py) \| [V1RepositoryRequestUpdateRepositoryDict](amazon_codeartifact/models/v1_repository_request_update_repository.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[UpdateRepositoryResult](amazon_codeartifact/models/update_repository_result.py), [UpdateRepositoryErrorBody](amazon_codeartifact/errors/update_repository_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRepositoryResult](amazon_codeartifact/models/update_repository_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRepositoryErrorBody](amazon_codeartifact/errors/update_repository_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Repository

> Source: [Repository](amazon_codeartifact/apis/repository.py)

<details>
<summary><code>def associate_external_connection2(domain: str, repository: str, external_connection: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateExternalConnectionResult, AssociateExternalConnection2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an existing external connection to a repository. One external connection is allowed per repository. A repository can have one or more upstream repositories, or an external connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository.with_raw_response.associate_external_connection2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateExternalConnectionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateExternalConnection2ErrorBody
```

**Async**

```python
result = await async_client.repository.with_raw_response.associate_external_connection2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateExternalConnectionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateExternalConnection2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository. |
| <code>repository</code> | <code>str</code> | The name of the repository to which the external connection is added. |
| <code>external_connection</code> | <code>str</code> | The name of the external connection to add to the repository. The following values are supported: public:npmjs - for the npm public repository. public:nuget-org - for the NuGet Gallery. public:pypi - for the Python Package Index. public:maven-central - for Maven Central. public:maven-googleandroid - for the Google Android repository. public:maven-gradleplugins - for the Gradle plugins repository. public:maven-commonsware - for the CommonsWare Android repository. public:maven-clojars - for the Clojars repository. public:ruby-gems-org - for RubyGems.org. public:crates-io - for Crates.io. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[AssociateExternalConnectionResult](amazon_codeartifact/models/associate_external_connection_result.py), [AssociateExternalConnection2ErrorBody](amazon_codeartifact/errors/associate_external_connection2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateExternalConnectionResult](amazon_codeartifact/models/associate_external_connection_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateExternalConnection2ErrorBody](amazon_codeartifact/errors/associate_external_connection2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_repository2(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryRequest | V1RepositoryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRepositoryResult, CreateRepository2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository.with_raw_response.create_repository2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRepository2ErrorBody
```

**Async**

```python
result = await async_client.repository.with_raw_response.create_repository2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRepository2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the created repository. |
| <code>repository</code> | <code>str</code> | The name of the repository to create. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1RepositoryRequest](amazon_codeartifact/models/v1_repository_request.py) \| [V1RepositoryRequestDict](amazon_codeartifact/models/v1_repository_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[CreateRepositoryResult](amazon_codeartifact/models/create_repository_result.py), [CreateRepository2ErrorBody](amazon_codeartifact/errors/create_repository2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRepositoryResult](amazon_codeartifact/models/create_repository_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRepository2ErrorBody](amazon_codeartifact/errors/create_repository2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_repository2(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteRepositoryResult, DeleteRepository2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository.with_raw_response.delete_repository2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepository2ErrorBody
```

**Async**

```python
result = await async_client.repository.with_raw_response.delete_repository2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepository2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository to delete. |
| <code>repository</code> | <code>str</code> | The name of the repository to delete. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeleteRepositoryResult](amazon_codeartifact/models/delete_repository_result.py), [DeleteRepository2ErrorBody](amazon_codeartifact/errors/delete_repository2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteRepositoryResult](amazon_codeartifact/models/delete_repository_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRepository2ErrorBody](amazon_codeartifact/errors/delete_repository2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_repository_permissions_policy2(domain: str, repository: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteRepositoryPermissionsPolicyResult, DeleteRepositoryPermissionsPolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the resource policy that is set on a repository. After a resource policy is deleted, the permissions allowed and denied by the deleted policy are removed. The effect of deleting a resource policy might not be immediate. Use DeleteRepositoryPermissionsPolicy with caution. After a policy is deleted, Amazon Web Services users, roles, and accounts lose permissions to perform the repository actions granted by the deleted policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository.with_raw_response.delete_repository_permissions_policy2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryPermissionsPolicy2ErrorBody
```

**Async**

```python
result = await async_client.repository.with_raw_response.delete_repository_permissions_policy2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryPermissionsPolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository associated with the resource policy to be deleted. |
| <code>repository</code> | <code>str</code> | The name of the repository that is associated with the resource policy to be deleted |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>policy_revision</code> | <code>str \| None</code> | The revision of the repository's resource policy to be deleted. This revision is used for optimistic locking, which prevents others from accidentally overwriting your changes to the repository's resource policy.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DeleteRepositoryPermissionsPolicyResult](amazon_codeartifact/models/delete_repository_permissions_policy_result.py), [DeleteRepositoryPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/delete_repository_permissions_policy2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteRepositoryPermissionsPolicyResult](amazon_codeartifact/models/delete_repository_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRepositoryPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/delete_repository_permissions_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_repository2(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeRepositoryResult, DescribeRepository2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a RepositoryDescription object that contains detailed information about the requested repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository.with_raw_response.describe_repository2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRepository2ErrorBody
```

**Async**

```python
result = await async_client.repository.with_raw_response.describe_repository2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRepository2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository to describe. |
| <code>repository</code> | <code>str</code> | A string that specifies the name of the requested repository. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DescribeRepositoryResult](amazon_codeartifact/models/describe_repository_result.py), [DescribeRepository2ErrorBody](amazon_codeartifact/errors/describe_repository2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeRepositoryResult](amazon_codeartifact/models/describe_repository_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeRepository2ErrorBody](amazon_codeartifact/errors/describe_repository2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_external_connection2(domain: str, repository: str, external_connection: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateExternalConnectionResult, DisassociateExternalConnection2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an existing external connection from a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository.with_raw_response.disassociate_external_connection2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateExternalConnectionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateExternalConnection2ErrorBody
```

**Async**

```python
result = await async_client.repository.with_raw_response.disassociate_external_connection2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateExternalConnectionResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateExternalConnection2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository from which to remove the external repository. |
| <code>repository</code> | <code>str</code> | The name of the repository from which the external connection will be removed. |
| <code>external_connection</code> | <code>str</code> | The name of the external connection to be removed from the repository. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[DisassociateExternalConnectionResult](amazon_codeartifact/models/disassociate_external_connection_result.py), [DisassociateExternalConnection2ErrorBody](amazon_codeartifact/errors/disassociate_external_connection2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateExternalConnectionResult](amazon_codeartifact/models/disassociate_external_connection_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateExternalConnection2ErrorBody](amazon_codeartifact/errors/disassociate_external_connection2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_repository_endpoint2(domain: str, repository: str, format_: FormatGetAssociatedPackageGroupOrStr, *, domain_owner: str | None = None, endpoint_type: EndpointTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRepositoryEndpointResult, GetRepositoryEndpoint2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the endpoint of a repository for a specific package format. A repository has one endpoint for each package format: cargo generic maven npm nuget pypi ruby swift

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository.with_raw_response.get_repository_endpoint2(
    "some example string", "some example string", FormatGetAssociatedPackageGroup.NPM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRepositoryEndpointResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryEndpoint2ErrorBody
```

**Async**

```python
result = await async_client.repository.with_raw_response.get_repository_endpoint2(
    "some example string", "some example string", FormatGetAssociatedPackageGroup.NPM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRepositoryEndpointResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryEndpoint2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain that contains the repository. |
| <code>repository</code> | <code>str</code> | The name of the repository. |
| <code>format_</code> | <code>[FormatGetAssociatedPackageGroupOrStr](amazon_codeartifact/models/enums/format_get_associated_package_group.py)</code> | Returns which endpoint of a repository to return. A repository has one endpoint for each package format. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain that contains the repository. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>endpoint_type</code> | <code>[EndpointTypeOrStr](amazon_codeartifact/models/enums/endpoint_type.py) \| None</code> | A string that specifies the type of endpoint.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetRepositoryEndpointResult](amazon_codeartifact/models/get_repository_endpoint_result.py), [GetRepositoryEndpoint2ErrorBody](amazon_codeartifact/errors/get_repository_endpoint2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRepositoryEndpointResult](amazon_codeartifact/models/get_repository_endpoint_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRepositoryEndpoint2ErrorBody](amazon_codeartifact/errors/get_repository_endpoint2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_repository_permissions_policy2(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRepositoryPermissionsPolicyResult, GetRepositoryPermissionsPolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the resource policy that is set on a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository.with_raw_response.get_repository_permissions_policy2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryPermissionsPolicy2ErrorBody
```

**Async**

```python
result = await async_client.repository.with_raw_response.get_repository_permissions_policy2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryPermissionsPolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain containing the repository whose associated resource policy is to be retrieved. |
| <code>repository</code> | <code>str</code> | The name of the repository whose associated resource policy is to be retrieved. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[GetRepositoryPermissionsPolicyResult](amazon_codeartifact/models/get_repository_permissions_policy_result.py), [GetRepositoryPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/get_repository_permissions_policy2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRepositoryPermissionsPolicyResult](amazon_codeartifact/models/get_repository_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRepositoryPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/get_repository_permissions_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_repository_permissions_policy2(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutRepositoryPermissionsPolicyResult, PutRepositoryPermissionsPolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the resource policy on a repository that specifies permissions to access it. When you call PutRepositoryPermissionsPolicy, the resource policy on the repository is ignored when evaluting permissions. This ensures that the owner of a repository cannot lock themselves out of the repository, which would prevent them from being able to update the resource policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository.with_raw_response.put_repository_permissions_policy2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRepositoryPermissionsPolicy2ErrorBody
```

**Async**

```python
result = await async_client.repository.with_raw_response.put_repository_permissions_policy2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutRepositoryPermissionsPolicyResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRepositoryPermissionsPolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain containing the repository to set the resource policy on. |
| <code>repository</code> | <code>str</code> | The name of the repository to set the resource policy on. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1RepositoryPermissionsPolicyRequest](amazon_codeartifact/models/v1_repository_permissions_policy_request.py) \| [V1RepositoryPermissionsPolicyRequestDict](amazon_codeartifact/models/v1_repository_permissions_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[PutRepositoryPermissionsPolicyResult](amazon_codeartifact/models/put_repository_permissions_policy_result.py), [PutRepositoryPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/put_repository_permissions_policy2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutRepositoryPermissionsPolicyResult](amazon_codeartifact/models/put_repository_permissions_policy_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutRepositoryPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/put_repository_permissions_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_repository2(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRepositoryResult, UpdateRepository2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update the properties of a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository.with_raw_response.update_repository2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRepository2ErrorBody
```

**Async**

```python
result = await async_client.repository.with_raw_response.update_repository2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRepositoryResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRepository2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain</code> | <code>str</code> | The name of the domain associated with the repository to update. |
| <code>repository</code> | <code>str</code> | The name of the repository to update. |
| <code>domain_owner</code> | <code>str \| None</code> | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1RepositoryRequestUpdateRepository](amazon_codeartifact/models/v1_repository_request_update_repository.py) \| [V1RepositoryRequestUpdateRepositoryDict](amazon_codeartifact/models/v1_repository_request_update_repository.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[UpdateRepositoryResult](amazon_codeartifact/models/update_repository_result.py), [UpdateRepository2ErrorBody](amazon_codeartifact/errors/update_repository2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRepositoryResult](amazon_codeartifact/models/update_repository_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRepository2ErrorBody](amazon_codeartifact/errors/update_repository2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeartifact/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeartifact/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TagApi

> Source: [TagApi](amazon_codeartifact/apis/tag_api.py)

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: V1TagRequest | V1TagRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates tags for a resource in CodeArtifact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.tag_resource("some example string")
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
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that you want to add or update tags for. |
| <code>body</code> | <code>[V1TagRequest](amazon_codeartifact/models/v1_tag_request.py) \| [V1TagRequestDict](amazon_codeartifact/models/v1_tag_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_codeartifact/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_codeartifact/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_codeartifact/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResult, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about Amazon Web Services tags for a specified Amazon Resource Name (ARN) in CodeArtifact.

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
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResult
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
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource to get tags for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;[ListTagsForResourceResult](amazon_codeartifact/models/list_tags_for_resource_result.py), [ListTagsForResourceErrorBody](amazon_codeartifact/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResult](amazon_codeartifact/models/list_tags_for_resource_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_codeartifact/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource2(resource_arn: str, *, body: V1TagRequest | V1TagRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates tags for a resource in CodeArtifact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that you want to add or update tags for. |
| <code>body</code> | <code>[V1TagRequest](amazon_codeartifact/models/v1_tag_request.py) \| [V1TagRequestDict](amazon_codeartifact/models/v1_tag_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResource2ErrorBody](amazon_codeartifact/errors/tag_resource2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResource2ErrorBody](amazon_codeartifact/errors/tag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeartifact/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Untag

> Source: [Untag](amazon_codeartifact/apis/untag.py)

<details>
<summary><code>def untag_resource(resource_arn: str, *, body: V1UntagRequest | V1UntagRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a resource in CodeArtifact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.untag.with_raw_response.untag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.untag.with_raw_response.untag_resource("some example string")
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
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that you want to remove tags from. |
| <code>body</code> | <code>[V1UntagRequest](amazon_codeartifact/models/v1_untag_request.py) \| [V1UntagRequestDict](amazon_codeartifact/models/v1_untag_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeartifact/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_codeartifact/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_codeartifact/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeartifact/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codeartifact/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeartifact/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeartifact/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeartifact/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

