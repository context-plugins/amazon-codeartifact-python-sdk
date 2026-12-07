<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_codeartifact/apis/operations.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.get_associated_package_group

- **Route**: `GET /v1/get-associated-package-group`
- **Auth**: `sigv4`
- **Signature**: `def get_associated_package_group(domain: str, format_: FormatGetAssociatedPackageGroupOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `format_`, `package`
- **Params**: `domain` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query
- **Returns (parsed)**: `GetAssociatedPackageGroupResult`
- **Returns (raw)**: `ApiResult[GetAssociatedPackageGroupResult, GetAssociatedPackageGroupErrorBody]`
- **Error**: `GetAssociatedPackageGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatGetAssociatedPackageGroupOrStr` | `amazon_codeartifact/models/enums/format_get_associated_package_group.py` |
| `GetAssociatedPackageGroupResult` | `amazon_codeartifact/models/get_associated_package_group_result.py` |
| `GetAssociatedPackageGroupErrorBody` | `amazon_codeartifact/errors/get_associated_package_group_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.operations.list_allowed_repositories_for_group

- **Route**: `GET /v1/package-group-allowed-repositories`
- **Auth**: `sigv4`
- **Signature**: `def list_allowed_repositories_for_group(domain: str, package_group: str, origin_restriction_type: OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `package_group`, `origin_restriction_type`
- **Params**: `domain` — query · `package_group` — query `package-group` · `origin_restriction_type` — query `originRestrictionType` · `domain_owner` — query `domain-owner` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListAllowedRepositoriesForGroupResult`
- **Returns (raw)**: `ApiResult[ListAllowedRepositoriesForGroupResult, ListAllowedRepositoriesForGroupErrorBody]`
- **Error**: `ListAllowedRepositoriesForGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr` | `amazon_codeartifact/models/enums/origin_restriction_type_list_allowed_repositories_for_group.py` |
| `ListAllowedRepositoriesForGroupResult` | `amazon_codeartifact/models/list_allowed_repositories_for_group_result.py` |
| `ListAllowedRepositoriesForGroupErrorBody` | `amazon_codeartifact/errors/list_allowed_repositories_for_group_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.operations.list_associated_packages

- **Route**: `GET /v1/list-associated-packages`
- **Auth**: `sigv4`
- **Signature**: `def list_associated_packages(domain: str, package_group: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, preview: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `package_group`
- **Params**: `domain` — query · `package_group` — query `package-group` · `domain_owner` — query `domain-owner` · `max_results` — query `max-results` · `next_token` — query `next-token` · `preview` — query
- **Returns (parsed)**: `ListAssociatedPackagesResult`
- **Returns (raw)**: `ApiResult[ListAssociatedPackagesResult, ListAssociatedPackagesErrorBody]`
- **Error**: `ListAssociatedPackagesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAssociatedPackagesResult` | `amazon_codeartifact/models/list_associated_packages_result.py` |
| `ListAssociatedPackagesErrorBody` | `amazon_codeartifact/errors/list_associated_packages_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.operations.list_package_groups

- **Route**: `POST /v1/package-groups`
- **Auth**: `sigv4`
- **Signature**: `def list_package_groups(domain: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, prefix: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner` · `max_results` — query `max-results` · `next_token` — query `next-token` · `prefix` — query
- **Returns (parsed)**: `ListPackageGroupsResult`
- **Returns (raw)**: `ApiResult[ListPackageGroupsResult, ListPackageGroupsErrorBody]`
- **Error**: `ListPackageGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPackageGroupsResult` | `amazon_codeartifact/models/list_package_groups_result.py` |
| `ListPackageGroupsErrorBody` | `amazon_codeartifact/errors/list_package_groups_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.operations.list_sub_package_groups

- **Route**: `POST /v1/package-groups/sub-groups`
- **Auth**: `sigv4`
- **Signature**: `def list_sub_package_groups(domain: str, package_group: str, *, domain_owner: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `package_group`
- **Params**: `domain` — query · `package_group` — query `package-group` · `domain_owner` — query `domain-owner` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListSubPackageGroupsResult`
- **Returns (raw)**: `ApiResult[ListSubPackageGroupsResult, ListSubPackageGroupsErrorBody]`
- **Error**: `ListSubPackageGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSubPackageGroupsResult` | `amazon_codeartifact/models/list_sub_package_groups_result.py` |
| `ListSubPackageGroupsErrorBody` | `amazon_codeartifact/errors/list_sub_package_groups_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.operations.update_package_group_origin_configuration

- **Route**: `PUT /v1/package-group-origin-configuration`
- **Auth**: `sigv4`
- **Signature**: `def update_package_group_origin_configuration(domain: str, package_group: str, *, domain_owner: str | None = None, body: V1PackageGroupOriginConfigurationRequest | V1PackageGroupOriginConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `package_group`
- **Params**: `domain` — query · `package_group` — query `package-group` · `domain_owner` — query `domain-owner` · `body` — JSON body
- **Returns (parsed)**: `UpdatePackageGroupOriginConfigurationResult`
- **Returns (raw)**: `ApiResult[UpdatePackageGroupOriginConfigurationResult, UpdatePackageGroupOriginConfigurationErrorBody]`
- **Error**: `UpdatePackageGroupOriginConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1PackageGroupOriginConfigurationRequest` | `amazon_codeartifact/models/v1_package_group_origin_configuration_request.py` |
| `V1PackageGroupOriginConfigurationRequestDict` | `amazon_codeartifact/models/v1_package_group_origin_configuration_request.py` |
| `UpdatePackageGroupOriginConfigurationResult` | `amazon_codeartifact/models/update_package_group_origin_configuration_result.py` |
| `UpdatePackageGroupOriginConfigurationErrorBody` | `amazon_codeartifact/errors/update_package_group_origin_configuration_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

