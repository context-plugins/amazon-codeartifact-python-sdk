<!-- Generated file — do not edit; regenerated with the SDK. -->

# Domains — operations

Accessor: `client.domains` · Source: `amazon_codeartifact/apis/domains.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domains.create_domain2

- **Route**: `POST /v1/domain`
- **Auth**: `sigv4`
- **Signature**: `def create_domain2(domain: str, *, body: V1DomainRequest | V1DomainRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `body` — JSON body
- **Returns (parsed)**: `CreateDomainResult`
- **Returns (raw)**: `ApiResult[CreateDomainResult, CreateDomain2ErrorBody]`
- **Error**: `CreateDomain2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DomainRequest` | `amazon_codeartifact/models/v1_domain_request.py` |
| `V1DomainRequestDict` | `amazon_codeartifact/models/v1_domain_request.py` |
| `CreateDomainResult` | `amazon_codeartifact/models/create_domain_result.py` |
| `CreateDomain2ErrorBody` | `amazon_codeartifact/errors/create_domain2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domains.delete_domain2

- **Route**: `DELETE /v1/domain`
- **Auth**: `sigv4`
- **Signature**: `def delete_domain2(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `DeleteDomainResult`
- **Returns (raw)**: `ApiResult[DeleteDomainResult, DeleteDomain2ErrorBody]`
- **Error**: `DeleteDomain2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainResult` | `amazon_codeartifact/models/delete_domain_result.py` |
| `DeleteDomain2ErrorBody` | `amazon_codeartifact/errors/delete_domain2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domains.delete_domain_permissions_policy2

- **Route**: `DELETE /v1/domain/permissions/policy`
- **Auth**: `sigv4`
- **Signature**: `def delete_domain_permissions_policy2(domain: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner` · `policy_revision` — query `policy-revision`
- **Returns (parsed)**: `DeleteDomainPermissionsPolicyResult`
- **Returns (raw)**: `ApiResult[DeleteDomainPermissionsPolicyResult, DeleteDomainPermissionsPolicy2ErrorBody]`
- **Error**: `DeleteDomainPermissionsPolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainPermissionsPolicyResult` | `amazon_codeartifact/models/delete_domain_permissions_policy_result.py` |
| `DeleteDomainPermissionsPolicy2ErrorBody` | `amazon_codeartifact/errors/delete_domain_permissions_policy2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domains.describe_domain2

- **Route**: `GET /v1/domain`
- **Auth**: `sigv4`
- **Signature**: `def describe_domain2(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `DescribeDomainResult`
- **Returns (raw)**: `ApiResult[DescribeDomainResult, DescribeDomain2ErrorBody]`
- **Error**: `DescribeDomain2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainResult` | `amazon_codeartifact/models/describe_domain_result.py` |
| `DescribeDomain2ErrorBody` | `amazon_codeartifact/errors/describe_domain2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domains.get_domain_permissions_policy2

- **Route**: `GET /v1/domain/permissions/policy`
- **Auth**: `sigv4`
- **Signature**: `def get_domain_permissions_policy2(domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `GetDomainPermissionsPolicyResult`
- **Returns (raw)**: `ApiResult[GetDomainPermissionsPolicyResult, GetDomainPermissionsPolicy2ErrorBody]`
- **Error**: `GetDomainPermissionsPolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainPermissionsPolicyResult` | `amazon_codeartifact/models/get_domain_permissions_policy_result.py` |
| `GetDomainPermissionsPolicy2ErrorBody` | `amazon_codeartifact/errors/get_domain_permissions_policy2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domains.list_domains

- **Route**: `POST /v1/domains`
- **Auth**: `sigv4`
- **Signature**: `def list_domains(*, body: V1DomainsRequest | V1DomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListDomainsResult`
- **Returns (raw)**: `ApiResult[ListDomainsResult, ListDomainsErrorBody]`
- **Error**: `ListDomainsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DomainsRequest` | `amazon_codeartifact/models/v1_domains_request.py` |
| `V1DomainsRequestDict` | `amazon_codeartifact/models/v1_domains_request.py` |
| `ListDomainsResult` | `amazon_codeartifact/models/list_domains_result.py` |
| `ListDomainsErrorBody` | `amazon_codeartifact/errors/list_domains_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domains.list_repositories_in_domain2

- **Route**: `POST /v1/domain/repositories`
- **Auth**: `sigv4`
- **Signature**: `def list_repositories_in_domain2(domain: str, *, domain_owner: str | None = None, administrator_account: str | None = None, repository_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner` · `administrator_account` — query `administrator-account` · `repository_prefix` — query `repository-prefix` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListRepositoriesInDomainResult`
- **Returns (raw)**: `ApiResult[ListRepositoriesInDomainResult, ListRepositoriesInDomain2ErrorBody]`
- **Error**: `ListRepositoriesInDomain2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRepositoriesInDomainResult` | `amazon_codeartifact/models/list_repositories_in_domain_result.py` |
| `ListRepositoriesInDomain2ErrorBody` | `amazon_codeartifact/errors/list_repositories_in_domain2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.domains.put_domain_permissions_policy2

- **Route**: `PUT /v1/domain/permissions/policy`
- **Auth**: `sigv4`
- **Signature**: `def put_domain_permissions_policy2(*, body: V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutDomainPermissionsPolicyResult`
- **Returns (raw)**: `ApiResult[PutDomainPermissionsPolicyResult, PutDomainPermissionsPolicy2ErrorBody]`
- **Error**: `PutDomainPermissionsPolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DomainPermissionsPolicyRequest` | `amazon_codeartifact/models/v1_domain_permissions_policy_request.py` |
| `V1DomainPermissionsPolicyRequestDict` | `amazon_codeartifact/models/v1_domain_permissions_policy_request.py` |
| `PutDomainPermissionsPolicyResult` | `amazon_codeartifact/models/put_domain_permissions_policy_result.py` |
| `PutDomainPermissionsPolicy2ErrorBody` | `amazon_codeartifact/errors/put_domain_permissions_policy2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

