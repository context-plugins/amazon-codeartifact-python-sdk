<!-- Generated file — do not edit; regenerated with the SDK. -->

# Domain — operations

Accessor: `client.domain` · Source: `amazon_codeartifact/apis/domain.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domain.create_domain

- **Route**: `POST /v1/domain`
- **Auth**: `sigv4`
- **Signature**: `def create_domain(domain: str, *, body: V1DomainRequest | V1DomainRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `body` — JSON body
- **Returns (parsed)**: `CreateDomainResult`
- **Returns (raw)**: `ApiResult[CreateDomainResult, CreateDomainErrorBody]`
- **Error**: `CreateDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DomainRequest` | `amazon_codeartifact/models/v1_domain_request.py` |
| `V1DomainRequestDict` | `amazon_codeartifact/models/v1_domain_request.py` |
| `CreateDomainResult` | `amazon_codeartifact/models/create_domain_result.py` |
| `CreateDomainErrorBody` | `amazon_codeartifact/errors/create_domain_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domain.delete_domain

- **Route**: `DELETE /v1/domain`
- **Auth**: `sigv4`
- **Signature**: `def delete_domain(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `DeleteDomainResult`
- **Returns (raw)**: `ApiResult[DeleteDomainResult, DeleteDomainErrorBody]`
- **Error**: `DeleteDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainResult` | `amazon_codeartifact/models/delete_domain_result.py` |
| `DeleteDomainErrorBody` | `amazon_codeartifact/errors/delete_domain_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domain.delete_domain_permissions_policy

- **Route**: `DELETE /v1/domain/permissions/policy`
- **Auth**: `sigv4`
- **Signature**: `def delete_domain_permissions_policy(domain: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner` · `policy_revision` — query `policy-revision`
- **Returns (parsed)**: `DeleteDomainPermissionsPolicyResult`
- **Returns (raw)**: `ApiResult[DeleteDomainPermissionsPolicyResult, DeleteDomainPermissionsPolicyErrorBody]`
- **Error**: `DeleteDomainPermissionsPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainPermissionsPolicyResult` | `amazon_codeartifact/models/delete_domain_permissions_policy_result.py` |
| `DeleteDomainPermissionsPolicyErrorBody` | `amazon_codeartifact/errors/delete_domain_permissions_policy_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domain.describe_domain

- **Route**: `GET /v1/domain`
- **Auth**: `sigv4`
- **Signature**: `def describe_domain(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `DescribeDomainResult`
- **Returns (raw)**: `ApiResult[DescribeDomainResult, DescribeDomainErrorBody]`
- **Error**: `DescribeDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainResult` | `amazon_codeartifact/models/describe_domain_result.py` |
| `DescribeDomainErrorBody` | `amazon_codeartifact/errors/describe_domain_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domain.get_domain_permissions_policy

- **Route**: `GET /v1/domain/permissions/policy`
- **Auth**: `sigv4`
- **Signature**: `def get_domain_permissions_policy(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `GetDomainPermissionsPolicyResult`
- **Returns (raw)**: `ApiResult[GetDomainPermissionsPolicyResult, GetDomainPermissionsPolicyErrorBody]`
- **Error**: `GetDomainPermissionsPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainPermissionsPolicyResult` | `amazon_codeartifact/models/get_domain_permissions_policy_result.py` |
| `GetDomainPermissionsPolicyErrorBody` | `amazon_codeartifact/errors/get_domain_permissions_policy_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domain.list_repositories_in_domain

- **Route**: `POST /v1/domain/repositories`
- **Auth**: `sigv4`
- **Signature**: `def list_repositories_in_domain(domain: str, *, domain_owner: str | None = None, administrator_account: str | None = None, repository_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner` · `administrator_account` — query `administrator-account` · `repository_prefix` — query `repository-prefix` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListRepositoriesInDomainResult`
- **Returns (raw)**: `ApiResult[ListRepositoriesInDomainResult, ListRepositoriesInDomainErrorBody]`
- **Error**: `ListRepositoriesInDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRepositoriesInDomainResult` | `amazon_codeartifact/models/list_repositories_in_domain_result.py` |
| `ListRepositoriesInDomainErrorBody` | `amazon_codeartifact/errors/list_repositories_in_domain_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domain.put_domain_permissions_policy

- **Route**: `PUT /v1/domain/permissions/policy`
- **Auth**: `sigv4`
- **Signature**: `def put_domain_permissions_policy(*, body: V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutDomainPermissionsPolicyResult`
- **Returns (raw)**: `ApiResult[PutDomainPermissionsPolicyResult, PutDomainPermissionsPolicyErrorBody]`
- **Error**: `PutDomainPermissionsPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DomainPermissionsPolicyRequest` | `amazon_codeartifact/models/v1_domain_permissions_policy_request.py` |
| `V1DomainPermissionsPolicyRequestDict` | `amazon_codeartifact/models/v1_domain_permissions_policy_request.py` |
| `PutDomainPermissionsPolicyResult` | `amazon_codeartifact/models/put_domain_permissions_policy_result.py` |
| `PutDomainPermissionsPolicyErrorBody` | `amazon_codeartifact/errors/put_domain_permissions_policy_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

