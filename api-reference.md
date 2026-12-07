# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonCodeartifactClient](amazon_codeartifact/client.py)

## AuthorizationToken

> Source: [AuthorizationToken](amazon_codeartifact/apis/authorization_token.py)

<details>
<summary><code>def get_authorization_token(domain: str, *, domain_owner: str | None = None, duration: int | None = None, request_options: RequestOptionsOrDict | None = None) -> GetAuthorizationTokenResult</code></summary>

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
try:
    response = client.authorization_token.get_authorization_token("some example string")
    # TODO: Handle 'response' of type GetAuthorizationTokenResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAuthorizationTokenErrorBody
```

**Async**

```python
try:
    response = await async_client.authorization_token.get_authorization_token("some example string")
    # TODO: Handle 'response' of type GetAuthorizationTokenResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAuthorizationTokenErrorBody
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

**OnSuccess**: <code>[GetAuthorizationTokenResult](amazon_codeartifact/models/get_authorization_token_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetAuthorizationTokenErrorBody](amazon_codeartifact/errors/get_authorization_token_error.py)&#93;</code>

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
<summary><code>def create_domain(domain: str, *, body: V1DomainRequest | V1DomainRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDomainResult</code></summary>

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
try:
    response = client.domain.create_domain("some example string")
    # TODO: Handle 'response' of type CreateDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.create_domain("some example string")
    # TODO: Handle 'response' of type CreateDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainErrorBody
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

**OnSuccess**: <code>[CreateDomainResult](amazon_codeartifact/models/create_domain_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[CreateDomainErrorBody](amazon_codeartifact/errors/create_domain_error.py)&#93;</code>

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
<summary><code>def delete_domain(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteDomainResult</code></summary>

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
try:
    response = client.domain.delete_domain("some example string")
    # TODO: Handle 'response' of type DeleteDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.delete_domain("some example string")
    # TODO: Handle 'response' of type DeleteDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainErrorBody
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

**OnSuccess**: <code>[DeleteDomainResult](amazon_codeartifact/models/delete_domain_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeleteDomainErrorBody](amazon_codeartifact/errors/delete_domain_error.py)&#93;</code>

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
<summary><code>def delete_domain_permissions_policy(domain: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteDomainPermissionsPolicyResult</code></summary>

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
try:
    response = client.domain.delete_domain_permissions_policy("some example string")
    # TODO: Handle 'response' of type DeleteDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainPermissionsPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.delete_domain_permissions_policy("some example string")
    # TODO: Handle 'response' of type DeleteDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainPermissionsPolicyErrorBody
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

**OnSuccess**: <code>[DeleteDomainPermissionsPolicyResult](amazon_codeartifact/models/delete_domain_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeleteDomainPermissionsPolicyErrorBody](amazon_codeartifact/errors/delete_domain_permissions_policy_error.py)&#93;</code>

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
<summary><code>def describe_domain(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainResult</code></summary>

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
try:
    response = client.domain.describe_domain("some example string")
    # TODO: Handle 'response' of type DescribeDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.describe_domain("some example string")
    # TODO: Handle 'response' of type DescribeDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainErrorBody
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

**OnSuccess**: <code>[DescribeDomainResult](amazon_codeartifact/models/describe_domain_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DescribeDomainErrorBody](amazon_codeartifact/errors/describe_domain_error.py)&#93;</code>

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
<summary><code>def get_domain_permissions_policy(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetDomainPermissionsPolicyResult</code></summary>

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
try:
    response = client.domain.get_domain_permissions_policy("some example string")
    # TODO: Handle 'response' of type GetDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainPermissionsPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.get_domain_permissions_policy("some example string")
    # TODO: Handle 'response' of type GetDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainPermissionsPolicyErrorBody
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

**OnSuccess**: <code>[GetDomainPermissionsPolicyResult](amazon_codeartifact/models/get_domain_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetDomainPermissionsPolicyErrorBody](amazon_codeartifact/errors/get_domain_permissions_policy_error.py)&#93;</code>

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
<summary><code>def list_repositories_in_domain(domain: str, *, domain_owner: str | None = None, administrator_account: str | None = None, repository_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListRepositoriesInDomainResult</code></summary>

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
try:
    response = client.domain.list_repositories_in_domain("some example string")
    # TODO: Handle 'response' of type ListRepositoriesInDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesInDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.list_repositories_in_domain("some example string")
    # TODO: Handle 'response' of type ListRepositoriesInDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesInDomainErrorBody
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

**OnSuccess**: <code>[ListRepositoriesInDomainResult](amazon_codeartifact/models/list_repositories_in_domain_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListRepositoriesInDomainErrorBody](amazon_codeartifact/errors/list_repositories_in_domain_error.py)&#93;</code>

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
<summary><code>def put_domain_permissions_policy(*, body: V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutDomainPermissionsPolicyResult</code></summary>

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
try:
    response = client.domain.put_domain_permissions_policy()
    # TODO: Handle 'response' of type PutDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutDomainPermissionsPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.put_domain_permissions_policy()
    # TODO: Handle 'response' of type PutDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutDomainPermissionsPolicyErrorBody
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

**OnSuccess**: <code>[PutDomainPermissionsPolicyResult](amazon_codeartifact/models/put_domain_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[PutDomainPermissionsPolicyErrorBody](amazon_codeartifact/errors/put_domain_permissions_policy_error.py)&#93;</code>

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
<summary><code>def create_domain2(domain: str, *, body: V1DomainRequest | V1DomainRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDomainResult</code></summary>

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
try:
    response = client.domains.create_domain2("some example string")
    # TODO: Handle 'response' of type CreateDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomain2ErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.create_domain2("some example string")
    # TODO: Handle 'response' of type CreateDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomain2ErrorBody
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

**OnSuccess**: <code>[CreateDomainResult](amazon_codeartifact/models/create_domain_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[CreateDomain2ErrorBody](amazon_codeartifact/errors/create_domain2_error.py)&#93;</code>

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
<summary><code>def delete_domain2(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteDomainResult</code></summary>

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
try:
    response = client.domains.delete_domain2("some example string")
    # TODO: Handle 'response' of type DeleteDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomain2ErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.delete_domain2("some example string")
    # TODO: Handle 'response' of type DeleteDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomain2ErrorBody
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

**OnSuccess**: <code>[DeleteDomainResult](amazon_codeartifact/models/delete_domain_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeleteDomain2ErrorBody](amazon_codeartifact/errors/delete_domain2_error.py)&#93;</code>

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
<summary><code>def delete_domain_permissions_policy2(domain: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteDomainPermissionsPolicyResult</code></summary>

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
try:
    response = client.domains.delete_domain_permissions_policy2("some example string")
    # TODO: Handle 'response' of type DeleteDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainPermissionsPolicy2ErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.delete_domain_permissions_policy2("some example string")
    # TODO: Handle 'response' of type DeleteDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainPermissionsPolicy2ErrorBody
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

**OnSuccess**: <code>[DeleteDomainPermissionsPolicyResult](amazon_codeartifact/models/delete_domain_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeleteDomainPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/delete_domain_permissions_policy2_error.py)&#93;</code>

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
<summary><code>def describe_domain2(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainResult</code></summary>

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
try:
    response = client.domains.describe_domain2("some example string")
    # TODO: Handle 'response' of type DescribeDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomain2ErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.describe_domain2("some example string")
    # TODO: Handle 'response' of type DescribeDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomain2ErrorBody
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

**OnSuccess**: <code>[DescribeDomainResult](amazon_codeartifact/models/describe_domain_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DescribeDomain2ErrorBody](amazon_codeartifact/errors/describe_domain2_error.py)&#93;</code>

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
<summary><code>def get_domain_permissions_policy2(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetDomainPermissionsPolicyResult</code></summary>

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
try:
    response = client.domains.get_domain_permissions_policy2("some example string")
    # TODO: Handle 'response' of type GetDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainPermissionsPolicy2ErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.get_domain_permissions_policy2("some example string")
    # TODO: Handle 'response' of type GetDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainPermissionsPolicy2ErrorBody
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

**OnSuccess**: <code>[GetDomainPermissionsPolicyResult](amazon_codeartifact/models/get_domain_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetDomainPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/get_domain_permissions_policy2_error.py)&#93;</code>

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
<summary><code>def list_domains(*, body: V1DomainsRequest | V1DomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDomainsResult</code></summary>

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
try:
    response = client.domains.list_domains()
    # TODO: Handle 'response' of type ListDomainsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainsErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.list_domains()
    # TODO: Handle 'response' of type ListDomainsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainsErrorBody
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

**OnSuccess**: <code>[ListDomainsResult](amazon_codeartifact/models/list_domains_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListDomainsErrorBody](amazon_codeartifact/errors/list_domains_error.py)&#93;</code>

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
<summary><code>def list_repositories_in_domain2(domain: str, *, domain_owner: str | None = None, administrator_account: str | None = None, repository_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListRepositoriesInDomainResult</code></summary>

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
try:
    response = client.domains.list_repositories_in_domain2("some example string")
    # TODO: Handle 'response' of type ListRepositoriesInDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesInDomain2ErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.list_repositories_in_domain2("some example string")
    # TODO: Handle 'response' of type ListRepositoriesInDomainResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesInDomain2ErrorBody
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

**OnSuccess**: <code>[ListRepositoriesInDomainResult](amazon_codeartifact/models/list_repositories_in_domain_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListRepositoriesInDomain2ErrorBody](amazon_codeartifact/errors/list_repositories_in_domain2_error.py)&#93;</code>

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
<summary><code>def put_domain_permissions_policy2(*, body: V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutDomainPermissionsPolicyResult</code></summary>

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
try:
    response = client.domains.put_domain_permissions_policy2()
    # TODO: Handle 'response' of type PutDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutDomainPermissionsPolicy2ErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.put_domain_permissions_policy2()
    # TODO: Handle 'response' of type PutDomainPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutDomainPermissionsPolicy2ErrorBody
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

**OnSuccess**: <code>[PutDomainPermissionsPolicyResult](amazon_codeartifact/models/put_domain_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[PutDomainPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/put_domain_permissions_policy2_error.py)&#93;</code>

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
<summary><code>def get_associated_package_group(domain: str, format_: FormatGetAssociatedPackageGroupOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetAssociatedPackageGroupResult</code></summary>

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
try:
    response = client.operations.get_associated_package_group(
        "some example string", FormatGetAssociatedPackageGroup.NPM, "some example string"
    )
    # TODO: Handle 'response' of type GetAssociatedPackageGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAssociatedPackageGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_associated_package_group(
        "some example string", FormatGetAssociatedPackageGroup.NPM, "some example string"
    )
    # TODO: Handle 'response' of type GetAssociatedPackageGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAssociatedPackageGroupErrorBody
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

**OnSuccess**: <code>[GetAssociatedPackageGroupResult](amazon_codeartifact/models/get_associated_package_group_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetAssociatedPackageGroupErrorBody](amazon_codeartifact/errors/get_associated_package_group_error.py)&#93;</code>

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
<summary><code>def list_allowed_repositories_for_group(domain: str, package_group: str, origin_restriction_type: OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAllowedRepositoriesForGroupResult</code></summary>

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
try:
    response = client.operations.list_allowed_repositories_for_group(
        "some example string",
        "some example string",
        OriginRestrictionTypeListAllowedRepositoriesForGroup.EXTERNAL_UPSTREAM,
    )
    # TODO: Handle 'response' of type ListAllowedRepositoriesForGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllowedRepositoriesForGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_allowed_repositories_for_group(
        "some example string",
        "some example string",
        OriginRestrictionTypeListAllowedRepositoriesForGroup.EXTERNAL_UPSTREAM,
    )
    # TODO: Handle 'response' of type ListAllowedRepositoriesForGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllowedRepositoriesForGroupErrorBody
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

**OnSuccess**: <code>[ListAllowedRepositoriesForGroupResult](amazon_codeartifact/models/list_allowed_repositories_for_group_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListAllowedRepositoriesForGroupErrorBody](amazon_codeartifact/errors/list_allowed_repositories_for_group_error.py)&#93;</code>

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
<summary><code>def list_associated_packages(domain: str, package_group: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, preview: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAssociatedPackagesResult</code></summary>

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
try:
    response = client.operations.list_associated_packages("some example string", "some example string")
    # TODO: Handle 'response' of type ListAssociatedPackagesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssociatedPackagesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_associated_packages("some example string", "some example string")
    # TODO: Handle 'response' of type ListAssociatedPackagesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssociatedPackagesErrorBody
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

**OnSuccess**: <code>[ListAssociatedPackagesResult](amazon_codeartifact/models/list_associated_packages_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListAssociatedPackagesErrorBody](amazon_codeartifact/errors/list_associated_packages_error.py)&#93;</code>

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
<summary><code>def list_package_groups(domain: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, prefix: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackageGroupsResult</code></summary>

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
try:
    response = client.operations.list_package_groups("some example string")
    # TODO: Handle 'response' of type ListPackageGroupsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageGroupsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_package_groups("some example string")
    # TODO: Handle 'response' of type ListPackageGroupsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageGroupsErrorBody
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

**OnSuccess**: <code>[ListPackageGroupsResult](amazon_codeartifact/models/list_package_groups_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListPackageGroupsErrorBody](amazon_codeartifact/errors/list_package_groups_error.py)&#93;</code>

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
<summary><code>def list_sub_package_groups(domain: str, package_group: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSubPackageGroupsResult</code></summary>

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
try:
    response = client.operations.list_sub_package_groups("some example string", "some example string")
    # TODO: Handle 'response' of type ListSubPackageGroupsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSubPackageGroupsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_sub_package_groups("some example string", "some example string")
    # TODO: Handle 'response' of type ListSubPackageGroupsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSubPackageGroupsErrorBody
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

**OnSuccess**: <code>[ListSubPackageGroupsResult](amazon_codeartifact/models/list_sub_package_groups_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListSubPackageGroupsErrorBody](amazon_codeartifact/errors/list_sub_package_groups_error.py)&#93;</code>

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
<summary><code>def update_package_group_origin_configuration(domain: str, package_group: str, *, domain_owner: str | None = None, body: V1PackageGroupOriginConfigurationRequest | V1PackageGroupOriginConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdatePackageGroupOriginConfigurationResult</code></summary>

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
try:
    response = client.operations.update_package_group_origin_configuration("some example string", "some example string")
    # TODO: Handle 'response' of type UpdatePackageGroupOriginConfigurationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageGroupOriginConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_package_group_origin_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdatePackageGroupOriginConfigurationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageGroupOriginConfigurationErrorBody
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

**OnSuccess**: <code>[UpdatePackageGroupOriginConfigurationResult](amazon_codeartifact/models/update_package_group_origin_configuration_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[UpdatePackageGroupOriginConfigurationErrorBody](amazon_codeartifact/errors/update_package_group_origin_configuration_error.py)&#93;</code>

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
<summary><code>def copy_package_versions(domain: str, source_repository: str, destination_repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CopyPackageVersionsResult</code></summary>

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
try:
    response = client.package.copy_package_versions(
        "some example string",
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
    )
    # TODO: Handle 'response' of type CopyPackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyPackageVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.package.copy_package_versions(
        "some example string",
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
    )
    # TODO: Handle 'response' of type CopyPackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyPackageVersionsErrorBody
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

**OnSuccess**: <code>[CopyPackageVersionsResult](amazon_codeartifact/models/copy_package_versions_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[CopyPackageVersionsErrorBody](amazon_codeartifact/errors/copy_package_versions_error.py)&#93;</code>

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
<summary><code>def delete_package(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeletePackageResult</code></summary>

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
try:
    response = client.package.delete_package(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DeletePackageResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackageErrorBody
```

**Async**

```python
try:
    response = await async_client.package.delete_package(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DeletePackageResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackageErrorBody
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

**OnSuccess**: <code>[DeletePackageResult](amazon_codeartifact/models/delete_package_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeletePackageErrorBody](amazon_codeartifact/errors/delete_package_error.py)&#93;</code>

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
<summary><code>def delete_package_versions(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeletePackageVersionsResult</code></summary>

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
try:
    response = client.package.delete_package_versions(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DeletePackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackageVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.package.delete_package_versions(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DeletePackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackageVersionsErrorBody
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

**OnSuccess**: <code>[DeletePackageVersionsResult](amazon_codeartifact/models/delete_package_versions_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeletePackageVersionsErrorBody](amazon_codeartifact/errors/delete_package_versions_error.py)&#93;</code>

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
<summary><code>def describe_package(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribePackageResult</code></summary>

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
try:
    response = client.package.describe_package(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DescribePackageResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackageErrorBody
```

**Async**

```python
try:
    response = await async_client.package.describe_package(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DescribePackageResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackageErrorBody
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

**OnSuccess**: <code>[DescribePackageResult](amazon_codeartifact/models/describe_package_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DescribePackageErrorBody](amazon_codeartifact/errors/describe_package_error.py)&#93;</code>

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
<summary><code>def describe_package_version(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribePackageVersionResult</code></summary>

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
try:
    response = client.package.describe_package_version(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type DescribePackageVersionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackageVersionErrorBody
```

**Async**

```python
try:
    response = await async_client.package.describe_package_version(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type DescribePackageVersionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackageVersionErrorBody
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

**OnSuccess**: <code>[DescribePackageVersionResult](amazon_codeartifact/models/describe_package_version_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DescribePackageVersionErrorBody](amazon_codeartifact/errors/describe_package_version_error.py)&#93;</code>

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
<summary><code>def dispose_package_versions(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DisposePackageVersionsResult</code></summary>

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
try:
    response = client.package.dispose_package_versions(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DisposePackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisposePackageVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.package.dispose_package_versions(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DisposePackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisposePackageVersionsErrorBody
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

**OnSuccess**: <code>[DisposePackageVersionsResult](amazon_codeartifact/models/dispose_package_versions_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DisposePackageVersionsErrorBody](amazon_codeartifact/errors/dispose_package_versions_error.py)&#93;</code>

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
<summary><code>def get_package_version_asset(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, *, domain_owner: str | None = None, namespace: str | None = None, revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetPackageVersionAssetResult</code></summary>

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
try:
    response = client.package.get_package_version_asset(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type GetPackageVersionAssetResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionAssetErrorBody
```

**Async**

```python
try:
    response = await async_client.package.get_package_version_asset(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type GetPackageVersionAssetResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionAssetErrorBody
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

**OnSuccess**: <code>[GetPackageVersionAssetResult](amazon_codeartifact/models/get_package_version_asset_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetPackageVersionAssetErrorBody](amazon_codeartifact/errors/get_package_version_asset_error.py)&#93;</code>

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
<summary><code>def get_package_version_readme(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetPackageVersionReadmeResult</code></summary>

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
try:
    response = client.package.get_package_version_readme(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type GetPackageVersionReadmeResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionReadmeErrorBody
```

**Async**

```python
try:
    response = await async_client.package.get_package_version_readme(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type GetPackageVersionReadmeResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionReadmeErrorBody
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

**OnSuccess**: <code>[GetPackageVersionReadmeResult](amazon_codeartifact/models/get_package_version_readme_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetPackageVersionReadmeErrorBody](amazon_codeartifact/errors/get_package_version_readme_error.py)&#93;</code>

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
<summary><code>def list_package_version_assets(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackageVersionAssetsResult</code></summary>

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
try:
    response = client.package.list_package_version_assets(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type ListPackageVersionAssetsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersionAssetsErrorBody
```

**Async**

```python
try:
    response = await async_client.package.list_package_version_assets(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type ListPackageVersionAssetsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersionAssetsErrorBody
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

**OnSuccess**: <code>[ListPackageVersionAssetsResult](amazon_codeartifact/models/list_package_version_assets_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListPackageVersionAssetsErrorBody](amazon_codeartifact/errors/list_package_version_assets_error.py)&#93;</code>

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
<summary><code>def list_package_version_dependencies(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackageVersionDependenciesResult</code></summary>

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
try:
    response = client.package.list_package_version_dependencies(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type ListPackageVersionDependenciesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersionDependenciesErrorBody
```

**Async**

```python
try:
    response = await async_client.package.list_package_version_dependencies(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type ListPackageVersionDependenciesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersionDependenciesErrorBody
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

**OnSuccess**: <code>[ListPackageVersionDependenciesResult](amazon_codeartifact/models/list_package_version_dependencies_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListPackageVersionDependenciesErrorBody](amazon_codeartifact/errors/list_package_version_dependencies_error.py)&#93;</code>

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
<summary><code>def list_package_versions(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, status: StatusListPackageVersionsOrStr | None = None, sort_by: SortByOrStr | None = None, max_results: int | None = None, next_token: str | None = None, origin_type: OriginTypeListPackageVersionsOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackageVersionsResult</code></summary>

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
try:
    response = client.package.list_package_versions(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type ListPackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.package.list_package_versions(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type ListPackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersionsErrorBody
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

**OnSuccess**: <code>[ListPackageVersionsResult](amazon_codeartifact/models/list_package_versions_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListPackageVersionsErrorBody](amazon_codeartifact/errors/list_package_versions_error.py)&#93;</code>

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
<summary><code>def publish_package_version(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, x_amz_content_sha256: str, *, domain_owner: str | None = None, namespace: str | None = None, unfinished: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PublishPackageVersionResult</code></summary>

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
try:
    response = client.package.publish_package_version(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type PublishPackageVersionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PublishPackageVersionErrorBody
```

**Async**

```python
try:
    response = await async_client.package.publish_package_version(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type PublishPackageVersionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PublishPackageVersionErrorBody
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

**OnSuccess**: <code>[PublishPackageVersionResult](amazon_codeartifact/models/publish_package_version_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[PublishPackageVersionErrorBody](amazon_codeartifact/errors/publish_package_version_error.py)&#93;</code>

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
<summary><code>def put_package_origin_configuration(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageRequest | V1PackageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutPackageOriginConfigurationResult</code></summary>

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
try:
    response = client.package.put_package_origin_configuration(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type PutPackageOriginConfigurationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPackageOriginConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.package.put_package_origin_configuration(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type PutPackageOriginConfigurationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPackageOriginConfigurationErrorBody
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

**OnSuccess**: <code>[PutPackageOriginConfigurationResult](amazon_codeartifact/models/put_package_origin_configuration_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[PutPackageOriginConfigurationErrorBody](amazon_codeartifact/errors/put_package_origin_configuration_error.py)&#93;</code>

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
<summary><code>def update_package_versions_status(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdatePackageVersionsStatusResult</code></summary>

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
try:
    response = client.package.update_package_versions_status(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type UpdatePackageVersionsStatusResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageVersionsStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.package.update_package_versions_status(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type UpdatePackageVersionsStatusResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageVersionsStatusErrorBody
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

**OnSuccess**: <code>[UpdatePackageVersionsStatusResult](amazon_codeartifact/models/update_package_versions_status_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[UpdatePackageVersionsStatusErrorBody](amazon_codeartifact/errors/update_package_versions_status_error.py)&#93;</code>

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
<summary><code>def create_package_group(domain: str, *, domain_owner: str | None = None, body: V1PackageGroupRequest | V1PackageGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatePackageGroupResult</code></summary>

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
try:
    response = client.package_group.create_package_group("some example string")
    # TODO: Handle 'response' of type CreatePackageGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePackageGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.package_group.create_package_group("some example string")
    # TODO: Handle 'response' of type CreatePackageGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePackageGroupErrorBody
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

**OnSuccess**: <code>[CreatePackageGroupResult](amazon_codeartifact/models/create_package_group_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[CreatePackageGroupErrorBody](amazon_codeartifact/errors/create_package_group_error.py)&#93;</code>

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
<summary><code>def delete_package_group(domain: str, package_group: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeletePackageGroupResult</code></summary>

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
try:
    response = client.package_group.delete_package_group("some example string", "some example string")
    # TODO: Handle 'response' of type DeletePackageGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackageGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.package_group.delete_package_group("some example string", "some example string")
    # TODO: Handle 'response' of type DeletePackageGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackageGroupErrorBody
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

**OnSuccess**: <code>[DeletePackageGroupResult](amazon_codeartifact/models/delete_package_group_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeletePackageGroupErrorBody](amazon_codeartifact/errors/delete_package_group_error.py)&#93;</code>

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
<summary><code>def describe_package_group(domain: str, package_group: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribePackageGroupResult</code></summary>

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
try:
    response = client.package_group.describe_package_group("some example string", "some example string")
    # TODO: Handle 'response' of type DescribePackageGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackageGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.package_group.describe_package_group("some example string", "some example string")
    # TODO: Handle 'response' of type DescribePackageGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackageGroupErrorBody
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

**OnSuccess**: <code>[DescribePackageGroupResult](amazon_codeartifact/models/describe_package_group_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DescribePackageGroupErrorBody](amazon_codeartifact/errors/describe_package_group_error.py)&#93;</code>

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
<summary><code>def list_package_groups2(domain: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, prefix: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackageGroupsResult</code></summary>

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
try:
    response = client.package_group.list_package_groups2("some example string")
    # TODO: Handle 'response' of type ListPackageGroupsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageGroups2ErrorBody
```

**Async**

```python
try:
    response = await async_client.package_group.list_package_groups2("some example string")
    # TODO: Handle 'response' of type ListPackageGroupsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageGroups2ErrorBody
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

**OnSuccess**: <code>[ListPackageGroupsResult](amazon_codeartifact/models/list_package_groups_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListPackageGroups2ErrorBody](amazon_codeartifact/errors/list_package_groups2_error.py)&#93;</code>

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
<summary><code>def list_sub_package_groups2(domain: str, package_group: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSubPackageGroupsResult</code></summary>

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
try:
    response = client.package_group.list_sub_package_groups2("some example string", "some example string")
    # TODO: Handle 'response' of type ListSubPackageGroupsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSubPackageGroups2ErrorBody
```

**Async**

```python
try:
    response = await async_client.package_group.list_sub_package_groups2("some example string", "some example string")
    # TODO: Handle 'response' of type ListSubPackageGroupsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSubPackageGroups2ErrorBody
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

**OnSuccess**: <code>[ListSubPackageGroupsResult](amazon_codeartifact/models/list_sub_package_groups_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListSubPackageGroups2ErrorBody](amazon_codeartifact/errors/list_sub_package_groups2_error.py)&#93;</code>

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
<summary><code>def update_package_group(domain: str, *, domain_owner: str | None = None, body: V1PackageGroupRequestUpdatePackageGroup | V1PackageGroupRequestUpdatePackageGroupDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdatePackageGroupResult</code></summary>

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
try:
    response = client.package_group.update_package_group("some example string")
    # TODO: Handle 'response' of type UpdatePackageGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.package_group.update_package_group("some example string")
    # TODO: Handle 'response' of type UpdatePackageGroupResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageGroupErrorBody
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

**OnSuccess**: <code>[UpdatePackageGroupResult](amazon_codeartifact/models/update_package_group_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[UpdatePackageGroupErrorBody](amazon_codeartifact/errors/update_package_group_error.py)&#93;</code>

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
<summary><code>def copy_package_versions2(domain: str, source_repository: str, destination_repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CopyPackageVersionsResult</code></summary>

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
try:
    response = client.packages.copy_package_versions2(
        "some example string",
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
    )
    # TODO: Handle 'response' of type CopyPackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyPackageVersions2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.copy_package_versions2(
        "some example string",
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
    )
    # TODO: Handle 'response' of type CopyPackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyPackageVersions2ErrorBody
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

**OnSuccess**: <code>[CopyPackageVersionsResult](amazon_codeartifact/models/copy_package_versions_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[CopyPackageVersions2ErrorBody](amazon_codeartifact/errors/copy_package_versions2_error.py)&#93;</code>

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
<summary><code>def delete_package2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeletePackageResult</code></summary>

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
try:
    response = client.packages.delete_package2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DeletePackageResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackage2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.delete_package2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DeletePackageResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackage2ErrorBody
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

**OnSuccess**: <code>[DeletePackageResult](amazon_codeartifact/models/delete_package_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeletePackage2ErrorBody](amazon_codeartifact/errors/delete_package2_error.py)&#93;</code>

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
<summary><code>def delete_package_versions2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeletePackageVersionsResult</code></summary>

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
try:
    response = client.packages.delete_package_versions2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DeletePackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackageVersions2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.delete_package_versions2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DeletePackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackageVersions2ErrorBody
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

**OnSuccess**: <code>[DeletePackageVersionsResult](amazon_codeartifact/models/delete_package_versions_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeletePackageVersions2ErrorBody](amazon_codeartifact/errors/delete_package_versions2_error.py)&#93;</code>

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
<summary><code>def describe_package2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribePackageResult</code></summary>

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
try:
    response = client.packages.describe_package2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DescribePackageResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackage2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.describe_package2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DescribePackageResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackage2ErrorBody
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

**OnSuccess**: <code>[DescribePackageResult](amazon_codeartifact/models/describe_package_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DescribePackage2ErrorBody](amazon_codeartifact/errors/describe_package2_error.py)&#93;</code>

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
<summary><code>def describe_package_version2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribePackageVersionResult</code></summary>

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
try:
    response = client.packages.describe_package_version2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type DescribePackageVersionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackageVersion2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.describe_package_version2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type DescribePackageVersionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackageVersion2ErrorBody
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

**OnSuccess**: <code>[DescribePackageVersionResult](amazon_codeartifact/models/describe_package_version_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DescribePackageVersion2ErrorBody](amazon_codeartifact/errors/describe_package_version2_error.py)&#93;</code>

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
<summary><code>def dispose_package_versions2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DisposePackageVersionsResult</code></summary>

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
try:
    response = client.packages.dispose_package_versions2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DisposePackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisposePackageVersions2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.dispose_package_versions2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type DisposePackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisposePackageVersions2ErrorBody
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

**OnSuccess**: <code>[DisposePackageVersionsResult](amazon_codeartifact/models/dispose_package_versions_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DisposePackageVersions2ErrorBody](amazon_codeartifact/errors/dispose_package_versions2_error.py)&#93;</code>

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
<summary><code>def get_package_version_asset2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, *, domain_owner: str | None = None, namespace: str | None = None, revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetPackageVersionAssetResult</code></summary>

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
try:
    response = client.packages.get_package_version_asset2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type GetPackageVersionAssetResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionAsset2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.get_package_version_asset2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type GetPackageVersionAssetResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionAsset2ErrorBody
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

**OnSuccess**: <code>[GetPackageVersionAssetResult](amazon_codeartifact/models/get_package_version_asset_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetPackageVersionAsset2ErrorBody](amazon_codeartifact/errors/get_package_version_asset2_error.py)&#93;</code>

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
<summary><code>def get_package_version_readme2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetPackageVersionReadmeResult</code></summary>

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
try:
    response = client.packages.get_package_version_readme2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type GetPackageVersionReadmeResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionReadme2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.get_package_version_readme2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type GetPackageVersionReadmeResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionReadme2ErrorBody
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

**OnSuccess**: <code>[GetPackageVersionReadmeResult](amazon_codeartifact/models/get_package_version_readme_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetPackageVersionReadme2ErrorBody](amazon_codeartifact/errors/get_package_version_readme2_error.py)&#93;</code>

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
<summary><code>def list_package_version_assets2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackageVersionAssetsResult</code></summary>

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
try:
    response = client.packages.list_package_version_assets2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type ListPackageVersionAssetsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersionAssets2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.list_package_version_assets2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type ListPackageVersionAssetsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersionAssets2ErrorBody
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

**OnSuccess**: <code>[ListPackageVersionAssetsResult](amazon_codeartifact/models/list_package_version_assets_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListPackageVersionAssets2ErrorBody](amazon_codeartifact/errors/list_package_version_assets2_error.py)&#93;</code>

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
<summary><code>def list_package_version_dependencies2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackageVersionDependenciesResult</code></summary>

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
try:
    response = client.packages.list_package_version_dependencies2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type ListPackageVersionDependenciesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersionDependencies2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.list_package_version_dependencies2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type ListPackageVersionDependenciesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersionDependencies2ErrorBody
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

**OnSuccess**: <code>[ListPackageVersionDependenciesResult](amazon_codeartifact/models/list_package_version_dependencies_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListPackageVersionDependencies2ErrorBody](amazon_codeartifact/errors/list_package_version_dependencies2_error.py)&#93;</code>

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
<summary><code>def list_package_versions2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, status: StatusListPackageVersionsOrStr | None = None, sort_by: SortByOrStr | None = None, max_results: int | None = None, next_token: str | None = None, origin_type: OriginTypeListPackageVersionsOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackageVersionsResult</code></summary>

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
try:
    response = client.packages.list_package_versions2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type ListPackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersions2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.list_package_versions2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type ListPackageVersionsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackageVersions2ErrorBody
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

**OnSuccess**: <code>[ListPackageVersionsResult](amazon_codeartifact/models/list_package_versions_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListPackageVersions2ErrorBody](amazon_codeartifact/errors/list_package_versions2_error.py)&#93;</code>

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
<summary><code>def list_packages(domain: str, repository: str, *, domain_owner: str | None = None, format_: FormatVariantKdcpcjOrStr | None = None, namespace: str | None = None, package_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, publish: PublishListPackagesOrStr | None = None, upstream: UpstreamListPackagesOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackagesResult</code></summary>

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
try:
    response = client.packages.list_packages("some example string", "some example string")
    # TODO: Handle 'response' of type ListPackagesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackagesErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.list_packages("some example string", "some example string")
    # TODO: Handle 'response' of type ListPackagesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackagesErrorBody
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

**OnSuccess**: <code>[ListPackagesResult](amazon_codeartifact/models/list_packages_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListPackagesErrorBody](amazon_codeartifact/errors/list_packages_error.py)&#93;</code>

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
<summary><code>def publish_package_version2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, x_amz_content_sha256: str, *, domain_owner: str | None = None, namespace: str | None = None, unfinished: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PublishPackageVersionResult</code></summary>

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
try:
    response = client.packages.publish_package_version2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type PublishPackageVersionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PublishPackageVersion2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.publish_package_version2(
        "some example string",
        "some example string",
        FormatVariantKdcpcj.NPM,
        "some example string",
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type PublishPackageVersionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PublishPackageVersion2ErrorBody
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

**OnSuccess**: <code>[PublishPackageVersionResult](amazon_codeartifact/models/publish_package_version_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[PublishPackageVersion2ErrorBody](amazon_codeartifact/errors/publish_package_version2_error.py)&#93;</code>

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
<summary><code>def put_package_origin_configuration2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageRequest | V1PackageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutPackageOriginConfigurationResult</code></summary>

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
try:
    response = client.packages.put_package_origin_configuration2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type PutPackageOriginConfigurationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPackageOriginConfiguration2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.put_package_origin_configuration2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type PutPackageOriginConfigurationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPackageOriginConfiguration2ErrorBody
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

**OnSuccess**: <code>[PutPackageOriginConfigurationResult](amazon_codeartifact/models/put_package_origin_configuration_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[PutPackageOriginConfiguration2ErrorBody](amazon_codeartifact/errors/put_package_origin_configuration2_error.py)&#93;</code>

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
<summary><code>def update_package_versions_status2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdatePackageVersionsStatusResult</code></summary>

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
try:
    response = client.packages.update_package_versions_status2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type UpdatePackageVersionsStatusResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageVersionsStatus2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.update_package_versions_status2(
        "some example string", "some example string", FormatVariantKdcpcj.NPM, "some example string"
    )
    # TODO: Handle 'response' of type UpdatePackageVersionsStatusResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageVersionsStatus2ErrorBody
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

**OnSuccess**: <code>[UpdatePackageVersionsStatusResult](amazon_codeartifact/models/update_package_versions_status_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[UpdatePackageVersionsStatus2ErrorBody](amazon_codeartifact/errors/update_package_versions_status2_error.py)&#93;</code>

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
<summary><code>def associate_external_connection(domain: str, repository: str, external_connection: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> AssociateExternalConnectionResult</code></summary>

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
try:
    response = client.repositories.associate_external_connection(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type AssociateExternalConnectionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateExternalConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.associate_external_connection(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type AssociateExternalConnectionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateExternalConnectionErrorBody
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

**OnSuccess**: <code>[AssociateExternalConnectionResult](amazon_codeartifact/models/associate_external_connection_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[AssociateExternalConnectionErrorBody](amazon_codeartifact/errors/associate_external_connection_error.py)&#93;</code>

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
<summary><code>def create_repository(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryRequest | V1RepositoryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateRepositoryResult</code></summary>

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
try:
    response = client.repositories.create_repository("some example string", "some example string")
    # TODO: Handle 'response' of type CreateRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRepositoryErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.create_repository("some example string", "some example string")
    # TODO: Handle 'response' of type CreateRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRepositoryErrorBody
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

**OnSuccess**: <code>[CreateRepositoryResult](amazon_codeartifact/models/create_repository_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[CreateRepositoryErrorBody](amazon_codeartifact/errors/create_repository_error.py)&#93;</code>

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
<summary><code>def delete_repository(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteRepositoryResult</code></summary>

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
try:
    response = client.repositories.delete_repository("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRepositoryErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.delete_repository("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRepositoryErrorBody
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

**OnSuccess**: <code>[DeleteRepositoryResult](amazon_codeartifact/models/delete_repository_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeleteRepositoryErrorBody](amazon_codeartifact/errors/delete_repository_error.py)&#93;</code>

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
<summary><code>def delete_repository_permissions_policy(domain: str, repository: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteRepositoryPermissionsPolicyResult</code></summary>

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
try:
    response = client.repositories.delete_repository_permissions_policy("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRepositoryPermissionsPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.delete_repository_permissions_policy(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DeleteRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRepositoryPermissionsPolicyErrorBody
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

**OnSuccess**: <code>[DeleteRepositoryPermissionsPolicyResult](amazon_codeartifact/models/delete_repository_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeleteRepositoryPermissionsPolicyErrorBody](amazon_codeartifact/errors/delete_repository_permissions_policy_error.py)&#93;</code>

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
<summary><code>def describe_repository(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeRepositoryResult</code></summary>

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
try:
    response = client.repositories.describe_repository("some example string", "some example string")
    # TODO: Handle 'response' of type DescribeRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRepositoryErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.describe_repository("some example string", "some example string")
    # TODO: Handle 'response' of type DescribeRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRepositoryErrorBody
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

**OnSuccess**: <code>[DescribeRepositoryResult](amazon_codeartifact/models/describe_repository_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DescribeRepositoryErrorBody](amazon_codeartifact/errors/describe_repository_error.py)&#93;</code>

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
<summary><code>def disassociate_external_connection(domain: str, repository: str, external_connection: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DisassociateExternalConnectionResult</code></summary>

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
try:
    response = client.repositories.disassociate_external_connection(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateExternalConnectionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateExternalConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.disassociate_external_connection(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateExternalConnectionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateExternalConnectionErrorBody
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

**OnSuccess**: <code>[DisassociateExternalConnectionResult](amazon_codeartifact/models/disassociate_external_connection_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DisassociateExternalConnectionErrorBody](amazon_codeartifact/errors/disassociate_external_connection_error.py)&#93;</code>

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
<summary><code>def get_repository_endpoint(domain: str, repository: str, format_: FormatGetAssociatedPackageGroupOrStr, *, domain_owner: str | None = None, endpoint_type: EndpointTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> GetRepositoryEndpointResult</code></summary>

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
try:
    response = client.repositories.get_repository_endpoint(
        "some example string", "some example string", FormatGetAssociatedPackageGroup.NPM
    )
    # TODO: Handle 'response' of type GetRepositoryEndpointResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.get_repository_endpoint(
        "some example string", "some example string", FormatGetAssociatedPackageGroup.NPM
    )
    # TODO: Handle 'response' of type GetRepositoryEndpointResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryEndpointErrorBody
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

**OnSuccess**: <code>[GetRepositoryEndpointResult](amazon_codeartifact/models/get_repository_endpoint_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetRepositoryEndpointErrorBody](amazon_codeartifact/errors/get_repository_endpoint_error.py)&#93;</code>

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
<summary><code>def get_repository_permissions_policy(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetRepositoryPermissionsPolicyResult</code></summary>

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
try:
    response = client.repositories.get_repository_permissions_policy("some example string", "some example string")
    # TODO: Handle 'response' of type GetRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryPermissionsPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.get_repository_permissions_policy(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryPermissionsPolicyErrorBody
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

**OnSuccess**: <code>[GetRepositoryPermissionsPolicyResult](amazon_codeartifact/models/get_repository_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetRepositoryPermissionsPolicyErrorBody](amazon_codeartifact/errors/get_repository_permissions_policy_error.py)&#93;</code>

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
<summary><code>def list_repositories(*, repository_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListRepositoriesResult</code></summary>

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
try:
    response = client.repositories.list_repositories()
    # TODO: Handle 'response' of type ListRepositoriesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.list_repositories()
    # TODO: Handle 'response' of type ListRepositoriesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesErrorBody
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

**OnSuccess**: <code>[ListRepositoriesResult](amazon_codeartifact/models/list_repositories_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListRepositoriesErrorBody](amazon_codeartifact/errors/list_repositories_error.py)&#93;</code>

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
<summary><code>def put_repository_permissions_policy(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutRepositoryPermissionsPolicyResult</code></summary>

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
try:
    response = client.repositories.put_repository_permissions_policy("some example string", "some example string")
    # TODO: Handle 'response' of type PutRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRepositoryPermissionsPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.put_repository_permissions_policy(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type PutRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRepositoryPermissionsPolicyErrorBody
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

**OnSuccess**: <code>[PutRepositoryPermissionsPolicyResult](amazon_codeartifact/models/put_repository_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[PutRepositoryPermissionsPolicyErrorBody](amazon_codeartifact/errors/put_repository_permissions_policy_error.py)&#93;</code>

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
<summary><code>def update_repository(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateRepositoryResult</code></summary>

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
try:
    response = client.repositories.update_repository("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRepositoryErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.update_repository("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRepositoryErrorBody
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

**OnSuccess**: <code>[UpdateRepositoryResult](amazon_codeartifact/models/update_repository_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[UpdateRepositoryErrorBody](amazon_codeartifact/errors/update_repository_error.py)&#93;</code>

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
<summary><code>def associate_external_connection2(domain: str, repository: str, external_connection: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> AssociateExternalConnectionResult</code></summary>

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
try:
    response = client.repository.associate_external_connection2(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type AssociateExternalConnectionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateExternalConnection2ErrorBody
```

**Async**

```python
try:
    response = await async_client.repository.associate_external_connection2(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type AssociateExternalConnectionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateExternalConnection2ErrorBody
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

**OnSuccess**: <code>[AssociateExternalConnectionResult](amazon_codeartifact/models/associate_external_connection_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[AssociateExternalConnection2ErrorBody](amazon_codeartifact/errors/associate_external_connection2_error.py)&#93;</code>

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
<summary><code>def create_repository2(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryRequest | V1RepositoryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateRepositoryResult</code></summary>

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
try:
    response = client.repository.create_repository2("some example string", "some example string")
    # TODO: Handle 'response' of type CreateRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRepository2ErrorBody
```

**Async**

```python
try:
    response = await async_client.repository.create_repository2("some example string", "some example string")
    # TODO: Handle 'response' of type CreateRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRepository2ErrorBody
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

**OnSuccess**: <code>[CreateRepositoryResult](amazon_codeartifact/models/create_repository_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[CreateRepository2ErrorBody](amazon_codeartifact/errors/create_repository2_error.py)&#93;</code>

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
<summary><code>def delete_repository2(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteRepositoryResult</code></summary>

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
try:
    response = client.repository.delete_repository2("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRepository2ErrorBody
```

**Async**

```python
try:
    response = await async_client.repository.delete_repository2("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRepository2ErrorBody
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

**OnSuccess**: <code>[DeleteRepositoryResult](amazon_codeartifact/models/delete_repository_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeleteRepository2ErrorBody](amazon_codeartifact/errors/delete_repository2_error.py)&#93;</code>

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
<summary><code>def delete_repository_permissions_policy2(domain: str, repository: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteRepositoryPermissionsPolicyResult</code></summary>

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
try:
    response = client.repository.delete_repository_permissions_policy2("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRepositoryPermissionsPolicy2ErrorBody
```

**Async**

```python
try:
    response = await async_client.repository.delete_repository_permissions_policy2(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DeleteRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRepositoryPermissionsPolicy2ErrorBody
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

**OnSuccess**: <code>[DeleteRepositoryPermissionsPolicyResult](amazon_codeartifact/models/delete_repository_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DeleteRepositoryPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/delete_repository_permissions_policy2_error.py)&#93;</code>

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
<summary><code>def describe_repository2(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeRepositoryResult</code></summary>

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
try:
    response = client.repository.describe_repository2("some example string", "some example string")
    # TODO: Handle 'response' of type DescribeRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRepository2ErrorBody
```

**Async**

```python
try:
    response = await async_client.repository.describe_repository2("some example string", "some example string")
    # TODO: Handle 'response' of type DescribeRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRepository2ErrorBody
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

**OnSuccess**: <code>[DescribeRepositoryResult](amazon_codeartifact/models/describe_repository_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DescribeRepository2ErrorBody](amazon_codeartifact/errors/describe_repository2_error.py)&#93;</code>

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
<summary><code>def disassociate_external_connection2(domain: str, repository: str, external_connection: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DisassociateExternalConnectionResult</code></summary>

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
try:
    response = client.repository.disassociate_external_connection2(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateExternalConnectionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateExternalConnection2ErrorBody
```

**Async**

```python
try:
    response = await async_client.repository.disassociate_external_connection2(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateExternalConnectionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateExternalConnection2ErrorBody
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

**OnSuccess**: <code>[DisassociateExternalConnectionResult](amazon_codeartifact/models/disassociate_external_connection_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[DisassociateExternalConnection2ErrorBody](amazon_codeartifact/errors/disassociate_external_connection2_error.py)&#93;</code>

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
<summary><code>def get_repository_endpoint2(domain: str, repository: str, format_: FormatGetAssociatedPackageGroupOrStr, *, domain_owner: str | None = None, endpoint_type: EndpointTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> GetRepositoryEndpointResult</code></summary>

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
try:
    response = client.repository.get_repository_endpoint2(
        "some example string", "some example string", FormatGetAssociatedPackageGroup.NPM
    )
    # TODO: Handle 'response' of type GetRepositoryEndpointResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryEndpoint2ErrorBody
```

**Async**

```python
try:
    response = await async_client.repository.get_repository_endpoint2(
        "some example string", "some example string", FormatGetAssociatedPackageGroup.NPM
    )
    # TODO: Handle 'response' of type GetRepositoryEndpointResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryEndpoint2ErrorBody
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

**OnSuccess**: <code>[GetRepositoryEndpointResult](amazon_codeartifact/models/get_repository_endpoint_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetRepositoryEndpoint2ErrorBody](amazon_codeartifact/errors/get_repository_endpoint2_error.py)&#93;</code>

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
<summary><code>def get_repository_permissions_policy2(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetRepositoryPermissionsPolicyResult</code></summary>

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
try:
    response = client.repository.get_repository_permissions_policy2("some example string", "some example string")
    # TODO: Handle 'response' of type GetRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryPermissionsPolicy2ErrorBody
```

**Async**

```python
try:
    response = await async_client.repository.get_repository_permissions_policy2(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryPermissionsPolicy2ErrorBody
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

**OnSuccess**: <code>[GetRepositoryPermissionsPolicyResult](amazon_codeartifact/models/get_repository_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[GetRepositoryPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/get_repository_permissions_policy2_error.py)&#93;</code>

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
<summary><code>def put_repository_permissions_policy2(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutRepositoryPermissionsPolicyResult</code></summary>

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
try:
    response = client.repository.put_repository_permissions_policy2("some example string", "some example string")
    # TODO: Handle 'response' of type PutRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRepositoryPermissionsPolicy2ErrorBody
```

**Async**

```python
try:
    response = await async_client.repository.put_repository_permissions_policy2(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type PutRepositoryPermissionsPolicyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRepositoryPermissionsPolicy2ErrorBody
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

**OnSuccess**: <code>[PutRepositoryPermissionsPolicyResult](amazon_codeartifact/models/put_repository_permissions_policy_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[PutRepositoryPermissionsPolicy2ErrorBody](amazon_codeartifact/errors/put_repository_permissions_policy2_error.py)&#93;</code>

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
<summary><code>def update_repository2(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateRepositoryResult</code></summary>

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
try:
    response = client.repository.update_repository2("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRepository2ErrorBody
```

**Async**

```python
try:
    response = await async_client.repository.update_repository2("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateRepositoryResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRepository2ErrorBody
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

**OnSuccess**: <code>[UpdateRepositoryResult](amazon_codeartifact/models/update_repository_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[UpdateRepository2ErrorBody](amazon_codeartifact/errors/update_repository2_error.py)&#93;</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: V1TagRequest | V1TagRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tag_api.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tag_api.tag_resource("some example string")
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
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that you want to add or update tags for. |
| <code>body</code> | <code>[V1TagRequest](amazon_codeartifact/models/v1_tag_request.py) \| [V1TagRequestDict](amazon_codeartifact/models/v1_tag_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_codeartifact/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResult</code></summary>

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
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResult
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
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource to get tags for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResult](amazon_codeartifact/models/list_tags_for_resource_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_codeartifact/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource2(resource_arn: str, *, body: V1TagRequest | V1TagRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.tag_resource2("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResource2ErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource2("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResource2ErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[TagResource2ErrorBody](amazon_codeartifact/errors/tag_resource2_error.py)&#93;</code>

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
<summary><code>def untag_resource(resource_arn: str, *, body: V1UntagRequest | V1UntagRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.untag.untag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.untag.untag_resource("some example string")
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
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that you want to remove tags from. |
| <code>body</code> | <code>[V1UntagRequest](amazon_codeartifact/models/v1_untag_request.py) \| [V1UntagRequestDict](amazon_codeartifact/models/v1_untag_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeartifact/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_codeartifact/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_codeartifact/errors/untag_resource_error.py)&#93;</code>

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

