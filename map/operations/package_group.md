<!-- Generated file — do not edit; regenerated with the SDK. -->

# PackageGroup — operations

Accessor: `client.package_group` · Source: `amazon_codeartifact/apis/package_group.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.package_group.create_package_group

- **Route**: `POST /v1/package-group`
- **Auth**: `sigv4`
- **Signature**: `def create_package_group(domain: str, *, domain_owner: str | None = None, body: V1PackageGroupRequest | V1PackageGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner` · `body` — JSON body
- **Returns (parsed)**: `CreatePackageGroupResult`
- **Returns (raw)**: `ApiResult[CreatePackageGroupResult, CreatePackageGroupErrorBody]`
- **Error**: `CreatePackageGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1PackageGroupRequest` | `amazon_codeartifact/models/v1_package_group_request.py` |
| `V1PackageGroupRequestDict` | `amazon_codeartifact/models/v1_package_group_request.py` |
| `CreatePackageGroupResult` | `amazon_codeartifact/models/create_package_group_result.py` |
| `CreatePackageGroupErrorBody` | `amazon_codeartifact/errors/create_package_group_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package_group.delete_package_group

- **Route**: `DELETE /v1/package-group`
- **Auth**: `sigv4`
- **Signature**: `def delete_package_group(domain: str, package_group: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `package_group`
- **Params**: `domain` — query · `package_group` — query `package-group` · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `DeletePackageGroupResult`
- **Returns (raw)**: `ApiResult[DeletePackageGroupResult, DeletePackageGroupErrorBody]`
- **Error**: `DeletePackageGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePackageGroupResult` | `amazon_codeartifact/models/delete_package_group_result.py` |
| `DeletePackageGroupErrorBody` | `amazon_codeartifact/errors/delete_package_group_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package_group.describe_package_group

- **Route**: `GET /v1/package-group`
- **Auth**: `sigv4`
- **Signature**: `def describe_package_group(domain: str, package_group: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `package_group`
- **Params**: `domain` — query · `package_group` — query `package-group` · `domain_owner` — query `domain-owner`
- **Returns (parsed)**: `DescribePackageGroupResult`
- **Returns (raw)**: `ApiResult[DescribePackageGroupResult, DescribePackageGroupErrorBody]`
- **Error**: `DescribePackageGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribePackageGroupResult` | `amazon_codeartifact/models/describe_package_group_result.py` |
| `DescribePackageGroupErrorBody` | `amazon_codeartifact/errors/describe_package_group_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package_group.list_package_groups2

- **Route**: `POST /v1/package-groups`
- **Auth**: `sigv4`
- **Signature**: `def list_package_groups2(domain: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, prefix: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner` · `max_results` — query `max-results` · `next_token` — query `next-token` · `prefix` — query
- **Returns (parsed)**: `ListPackageGroupsResult`
- **Returns (raw)**: `ApiResult[ListPackageGroupsResult, ListPackageGroups2ErrorBody]`
- **Error**: `ListPackageGroups2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPackageGroupsResult` | `amazon_codeartifact/models/list_package_groups_result.py` |
| `ListPackageGroups2ErrorBody` | `amazon_codeartifact/errors/list_package_groups2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package_group.list_sub_package_groups2

- **Route**: `POST /v1/package-groups/sub-groups`
- **Auth**: `sigv4`
- **Signature**: `def list_sub_package_groups2(domain: str, package_group: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `package_group`
- **Params**: `domain` — query · `package_group` — query `package-group` · `domain_owner` — query `domain-owner` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListSubPackageGroupsResult`
- **Returns (raw)**: `ApiResult[ListSubPackageGroupsResult, ListSubPackageGroups2ErrorBody]`
- **Error**: `ListSubPackageGroups2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSubPackageGroupsResult` | `amazon_codeartifact/models/list_sub_package_groups_result.py` |
| `ListSubPackageGroups2ErrorBody` | `amazon_codeartifact/errors/list_sub_package_groups2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package_group.update_package_group

- **Route**: `PUT /v1/package-group`
- **Auth**: `sigv4`
- **Signature**: `def update_package_group(domain: str, *, domain_owner: str | None = None, body: V1PackageGroupRequestUpdatePackageGroup | V1PackageGroupRequestUpdatePackageGroupDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner` · `body` — JSON body
- **Returns (parsed)**: `UpdatePackageGroupResult`
- **Returns (raw)**: `ApiResult[UpdatePackageGroupResult, UpdatePackageGroupErrorBody]`
- **Error**: `UpdatePackageGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1PackageGroupRequestUpdatePackageGroup` | `amazon_codeartifact/models/v1_package_group_request_update_package_group.py` |
| `V1PackageGroupRequestUpdatePackageGroupDict` | `amazon_codeartifact/models/v1_package_group_request_update_package_group.py` |
| `UpdatePackageGroupResult` | `amazon_codeartifact/models/update_package_group_result.py` |
| `UpdatePackageGroupErrorBody` | `amazon_codeartifact/errors/update_package_group_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

