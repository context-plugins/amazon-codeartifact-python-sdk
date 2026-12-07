<!-- Generated file — do not edit; regenerated with the SDK. -->

# Repository — operations

Accessor: `client.repository` · Source: `amazon_codeartifact/apis/repository.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.repository.associate_external_connection2

- **Route**: `POST /v1/repository/external-connection`
- **Auth**: `sigv4`
- **Signature**: `def associate_external_connection2(domain: str, repository: str, external_connection: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `external_connection`
- **Params**: `domain` — query · `repository` — query · `external_connection` — query `external-connection` · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `AssociateExternalConnectionResult`
- **Returns (raw)**: `ApiResult[AssociateExternalConnectionResult, AssociateExternalConnection2ErrorBody]`
- **Error**: `AssociateExternalConnection2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssociateExternalConnectionResult` | `amazon_codeartifact/models/associate_external_connection_result.py` |
| `AssociateExternalConnection2ErrorBody` | `amazon_codeartifact/errors/associate_external_connection2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.repository.create_repository2

- **Route**: `POST /v1/repository`
- **Auth**: `sigv4`
- **Signature**: `def create_repository2(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryRequest | V1RepositoryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`
- **Params**: `domain` — query · `repository` — query · `domain_owner` — query `domain-owner` · `body` — JSON body
- **Returns (parsed)**: `CreateRepositoryResult`
- **Returns (raw)**: `ApiResult[CreateRepositoryResult, CreateRepository2ErrorBody]`
- **Error**: `CreateRepository2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1RepositoryRequest` | `amazon_codeartifact/models/v1_repository_request.py` |
| `V1RepositoryRequestDict` | `amazon_codeartifact/models/v1_repository_request.py` |
| `CreateRepositoryResult` | `amazon_codeartifact/models/create_repository_result.py` |
| `CreateRepository2ErrorBody` | `amazon_codeartifact/errors/create_repository2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.repository.delete_repository2

- **Route**: `DELETE /v1/repository`
- **Auth**: `sigv4`
- **Signature**: `def delete_repository2(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`
- **Params**: `domain` — query · `repository` — query · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `DeleteRepositoryResult`
- **Returns (raw)**: `ApiResult[DeleteRepositoryResult, DeleteRepository2ErrorBody]`
- **Error**: `DeleteRepository2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRepositoryResult` | `amazon_codeartifact/models/delete_repository_result.py` |
| `DeleteRepository2ErrorBody` | `amazon_codeartifact/errors/delete_repository2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.repository.delete_repository_permissions_policy2

- **Route**: `DELETE /v1/repository/permissions/policies`
- **Auth**: `sigv4`
- **Signature**: `def delete_repository_permissions_policy2(domain: str, repository: str, *, domain_owner: str | None = None, policy_revision: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`
- **Params**: `domain` — query · `repository` — query · `domain_owner` — query `domain-owner` · `policy_revision` — query `policy-revision`
- **Returns (parsed)**: `DeleteRepositoryPermissionsPolicyResult`
- **Returns (raw)**: `ApiResult[DeleteRepositoryPermissionsPolicyResult, DeleteRepositoryPermissionsPolicy2ErrorBody]`
- **Error**: `DeleteRepositoryPermissionsPolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRepositoryPermissionsPolicyResult` | `amazon_codeartifact/models/delete_repository_permissions_policy_result.py` |
| `DeleteRepositoryPermissionsPolicy2ErrorBody` | `amazon_codeartifact/errors/delete_repository_permissions_policy2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.repository.describe_repository2

- **Route**: `GET /v1/repository`
- **Auth**: `sigv4`
- **Signature**: `def describe_repository2(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`
- **Params**: `domain` — query · `repository` — query · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `DescribeRepositoryResult`
- **Returns (raw)**: `ApiResult[DescribeRepositoryResult, DescribeRepository2ErrorBody]`
- **Error**: `DescribeRepository2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeRepositoryResult` | `amazon_codeartifact/models/describe_repository_result.py` |
| `DescribeRepository2ErrorBody` | `amazon_codeartifact/errors/describe_repository2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.repository.disassociate_external_connection2

- **Route**: `DELETE /v1/repository/external-connection`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_external_connection2(domain: str, repository: str, external_connection: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `external_connection`
- **Params**: `domain` — query · `repository` — query · `external_connection` — query `external-connection` · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `DisassociateExternalConnectionResult`
- **Returns (raw)**: `ApiResult[DisassociateExternalConnectionResult, DisassociateExternalConnection2ErrorBody]`
- **Error**: `DisassociateExternalConnection2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateExternalConnectionResult` | `amazon_codeartifact/models/disassociate_external_connection_result.py` |
| `DisassociateExternalConnection2ErrorBody` | `amazon_codeartifact/errors/disassociate_external_connection2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.repository.get_repository_endpoint2

- **Route**: `GET /v1/repository/endpoint`
- **Auth**: `sigv4`
- **Signature**: `def get_repository_endpoint2(domain: str, repository: str, format_: FormatGetAssociatedPackageGroupOrStr, *, domain_owner: str | None = None, endpoint_type: EndpointTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `domain_owner` — query `domain-owner` · `endpoint_type` — query `endpointType`
- **Returns (parsed)**: `GetRepositoryEndpointResult`
- **Returns (raw)**: `ApiResult[GetRepositoryEndpointResult, GetRepositoryEndpoint2ErrorBody]`
- **Error**: `GetRepositoryEndpoint2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatGetAssociatedPackageGroupOrStr` | `amazon_codeartifact/models/enums/format_get_associated_package_group.py` |
| `EndpointTypeOrStr` | `amazon_codeartifact/models/enums/endpoint_type.py` |
| `GetRepositoryEndpointResult` | `amazon_codeartifact/models/get_repository_endpoint_result.py` |
| `GetRepositoryEndpoint2ErrorBody` | `amazon_codeartifact/errors/get_repository_endpoint2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.repository.get_repository_permissions_policy2

- **Route**: `GET /v1/repository/permissions/policy`
- **Auth**: `sigv4`
- **Signature**: `def get_repository_permissions_policy2(domain: str, repository: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`
- **Params**: `domain` — query · `repository` — query · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `GetRepositoryPermissionsPolicyResult`
- **Returns (raw)**: `ApiResult[GetRepositoryPermissionsPolicyResult, GetRepositoryPermissionsPolicy2ErrorBody]`
- **Error**: `GetRepositoryPermissionsPolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRepositoryPermissionsPolicyResult` | `amazon_codeartifact/models/get_repository_permissions_policy_result.py` |
| `GetRepositoryPermissionsPolicy2ErrorBody` | `amazon_codeartifact/errors/get_repository_permissions_policy2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.repository.put_repository_permissions_policy2

- **Route**: `PUT /v1/repository/permissions/policy`
- **Auth**: `sigv4`
- **Signature**: `def put_repository_permissions_policy2(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`
- **Params**: `domain` — query · `repository` — query · `domain_owner` — query `domain-owner` · `body` — JSON body
- **Returns (parsed)**: `PutRepositoryPermissionsPolicyResult`
- **Returns (raw)**: `ApiResult[PutRepositoryPermissionsPolicyResult, PutRepositoryPermissionsPolicy2ErrorBody]`
- **Error**: `PutRepositoryPermissionsPolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1RepositoryPermissionsPolicyRequest` | `amazon_codeartifact/models/v1_repository_permissions_policy_request.py` |
| `V1RepositoryPermissionsPolicyRequestDict` | `amazon_codeartifact/models/v1_repository_permissions_policy_request.py` |
| `PutRepositoryPermissionsPolicyResult` | `amazon_codeartifact/models/put_repository_permissions_policy_result.py` |
| `PutRepositoryPermissionsPolicy2ErrorBody` | `amazon_codeartifact/errors/put_repository_permissions_policy2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.repository.update_repository2

- **Route**: `PUT /v1/repository`
- **Auth**: `sigv4`
- **Signature**: `def update_repository2(domain: str, repository: str, *, domain_owner: str | None = None, body: V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`
- **Params**: `domain` — query · `repository` — query · `domain_owner` — query `domain-owner` · `body` — JSON body
- **Returns (parsed)**: `UpdateRepositoryResult`
- **Returns (raw)**: `ApiResult[UpdateRepositoryResult, UpdateRepository2ErrorBody]`
- **Error**: `UpdateRepository2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1RepositoryRequestUpdateRepository` | `amazon_codeartifact/models/v1_repository_request_update_repository.py` |
| `V1RepositoryRequestUpdateRepositoryDict` | `amazon_codeartifact/models/v1_repository_request_update_repository.py` |
| `UpdateRepositoryResult` | `amazon_codeartifact/models/update_repository_result.py` |
| `UpdateRepository2ErrorBody` | `amazon_codeartifact/errors/update_repository2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

