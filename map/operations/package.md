<!-- Generated file — do not edit; regenerated with the SDK. -->

# Package — operations

Accessor: `client.package` · Source: `amazon_codeartifact/apis/package.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.package.copy_package_versions

- **Route**: `POST /v1/package/versions/copy`
- **Auth**: `sigv4`
- **Signature**: `def copy_package_versions(domain: str, source_repository: str, destination_repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `source_repository`, `destination_repository`, `format_`, `package`
- **Params**: `domain` — query · `source_repository` — query `source-repository` · `destination_repository` — query `destination-repository` · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `body` — JSON body
- **Returns (parsed)**: `CopyPackageVersionsResult`
- **Returns (raw)**: `ApiResult[CopyPackageVersionsResult, CopyPackageVersionsErrorBody]`
- **Error**: `CopyPackageVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `V1PackageVersionsCopyRequest` | `amazon_codeartifact/models/v1_package_versions_copy_request.py` |
| `V1PackageVersionsCopyRequestDict` | `amazon_codeartifact/models/v1_package_versions_copy_request.py` |
| `CopyPackageVersionsResult` | `amazon_codeartifact/models/copy_package_versions_result.py` |
| `CopyPackageVersionsErrorBody` | `amazon_codeartifact/errors/copy_package_versions_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.delete_package

- **Route**: `DELETE /v1/package`
- **Auth**: `sigv4`
- **Signature**: `def delete_package(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query
- **Returns (parsed)**: `DeletePackageResult`
- **Returns (raw)**: `ApiResult[DeletePackageResult, DeletePackageErrorBody]`
- **Error**: `DeletePackageErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `DeletePackageResult` | `amazon_codeartifact/models/delete_package_result.py` |
| `DeletePackageErrorBody` | `amazon_codeartifact/errors/delete_package_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.delete_package_versions

- **Route**: `POST /v1/package/versions/delete`
- **Auth**: `sigv4`
- **Signature**: `def delete_package_versions(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `body` — JSON body
- **Returns (parsed)**: `DeletePackageVersionsResult`
- **Returns (raw)**: `ApiResult[DeletePackageVersionsResult, DeletePackageVersionsErrorBody]`
- **Error**: `DeletePackageVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `V1PackageVersionsDeleteRequest` | `amazon_codeartifact/models/v1_package_versions_delete_request.py` |
| `V1PackageVersionsDeleteRequestDict` | `amazon_codeartifact/models/v1_package_versions_delete_request.py` |
| `DeletePackageVersionsResult` | `amazon_codeartifact/models/delete_package_versions_result.py` |
| `DeletePackageVersionsErrorBody` | `amazon_codeartifact/errors/delete_package_versions_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.describe_package

- **Route**: `GET /v1/package`
- **Auth**: `sigv4`
- **Signature**: `def describe_package(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query
- **Returns (parsed)**: `DescribePackageResult`
- **Returns (raw)**: `ApiResult[DescribePackageResult, DescribePackageErrorBody]`
- **Error**: `DescribePackageErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `DescribePackageResult` | `amazon_codeartifact/models/describe_package_result.py` |
| `DescribePackageErrorBody` | `amazon_codeartifact/errors/describe_package_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.describe_package_version

- **Route**: `GET /v1/package/version`
- **Auth**: `sigv4`
- **Signature**: `def describe_package_version(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `domain_owner` — query `domain-owner` · `namespace` — query
- **Returns (parsed)**: `DescribePackageVersionResult`
- **Returns (raw)**: `ApiResult[DescribePackageVersionResult, DescribePackageVersionErrorBody]`
- **Error**: `DescribePackageVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `DescribePackageVersionResult` | `amazon_codeartifact/models/describe_package_version_result.py` |
| `DescribePackageVersionErrorBody` | `amazon_codeartifact/errors/describe_package_version_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.dispose_package_versions

- **Route**: `POST /v1/package/versions/dispose`
- **Auth**: `sigv4`
- **Signature**: `def dispose_package_versions(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `body` — JSON body
- **Returns (parsed)**: `DisposePackageVersionsResult`
- **Returns (raw)**: `ApiResult[DisposePackageVersionsResult, DisposePackageVersionsErrorBody]`
- **Error**: `DisposePackageVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `V1PackageVersionsDisposeRequest` | `amazon_codeartifact/models/v1_package_versions_dispose_request.py` |
| `V1PackageVersionsDisposeRequestDict` | `amazon_codeartifact/models/v1_package_versions_dispose_request.py` |
| `DisposePackageVersionsResult` | `amazon_codeartifact/models/dispose_package_versions_result.py` |
| `DisposePackageVersionsErrorBody` | `amazon_codeartifact/errors/dispose_package_versions_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.get_package_version_asset

- **Route**: `GET /v1/package/version/asset`
- **Auth**: `sigv4`
- **Signature**: `def get_package_version_asset(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, *, domain_owner: str | None = None, namespace: str | None = None, revision: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`, `asset`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `asset` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `revision` — query
- **Returns (parsed)**: `GetPackageVersionAssetResult`
- **Returns (raw)**: `ApiResult[GetPackageVersionAssetResult, GetPackageVersionAssetErrorBody]`
- **Error**: `GetPackageVersionAssetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `GetPackageVersionAssetResult` | `amazon_codeartifact/models/get_package_version_asset_result.py` |
| `GetPackageVersionAssetErrorBody` | `amazon_codeartifact/errors/get_package_version_asset_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.get_package_version_readme

- **Route**: `GET /v1/package/version/readme`
- **Auth**: `sigv4`
- **Signature**: `def get_package_version_readme(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `domain_owner` — query `domain-owner` · `namespace` — query
- **Returns (parsed)**: `GetPackageVersionReadmeResult`
- **Returns (raw)**: `ApiResult[GetPackageVersionReadmeResult, GetPackageVersionReadmeErrorBody]`
- **Error**: `GetPackageVersionReadmeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `GetPackageVersionReadmeResult` | `amazon_codeartifact/models/get_package_version_readme_result.py` |
| `GetPackageVersionReadmeErrorBody` | `amazon_codeartifact/errors/get_package_version_readme_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.list_package_version_assets

- **Route**: `POST /v1/package/version/assets`
- **Auth**: `sigv4`
- **Signature**: `def list_package_version_assets(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListPackageVersionAssetsResult`
- **Returns (raw)**: `ApiResult[ListPackageVersionAssetsResult, ListPackageVersionAssetsErrorBody]`
- **Error**: `ListPackageVersionAssetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `ListPackageVersionAssetsResult` | `amazon_codeartifact/models/list_package_version_assets_result.py` |
| `ListPackageVersionAssetsErrorBody` | `amazon_codeartifact/errors/list_package_version_assets_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.list_package_version_dependencies

- **Route**: `POST /v1/package/version/dependencies`
- **Auth**: `sigv4`
- **Signature**: `def list_package_version_dependencies(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `next_token` — query `next-token`
- **Returns (parsed)**: `ListPackageVersionDependenciesResult`
- **Returns (raw)**: `ApiResult[ListPackageVersionDependenciesResult, ListPackageVersionDependenciesErrorBody]`
- **Error**: `ListPackageVersionDependenciesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `ListPackageVersionDependenciesResult` | `amazon_codeartifact/models/list_package_version_dependencies_result.py` |
| `ListPackageVersionDependenciesErrorBody` | `amazon_codeartifact/errors/list_package_version_dependencies_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.list_package_versions

- **Route**: `POST /v1/package/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_package_versions(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, status: StatusListPackageVersionsOrStr | None = None, sort_by: SortByOrStr | None = None, max_results: int | None = None, next_token: str | None = None, origin_type: OriginTypeListPackageVersionsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `status` — query · `sort_by` — query `sortBy` · `max_results` — query `max-results` · `next_token` — query `next-token` · `origin_type` — query `originType`
- **Returns (parsed)**: `ListPackageVersionsResult`
- **Returns (raw)**: `ApiResult[ListPackageVersionsResult, ListPackageVersionsErrorBody]`
- **Error**: `ListPackageVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `StatusListPackageVersionsOrStr` | `amazon_codeartifact/models/enums/status_list_package_versions.py` |
| `SortByOrStr` | `amazon_codeartifact/models/enums/sort_by.py` |
| `OriginTypeListPackageVersionsOrStr` | `amazon_codeartifact/models/enums/origin_type_list_package_versions.py` |
| `ListPackageVersionsResult` | `amazon_codeartifact/models/list_package_versions_result.py` |
| `ListPackageVersionsErrorBody` | `amazon_codeartifact/errors/list_package_versions_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.publish_package_version

- **Route**: `POST /v1/package/version/publish`
- **Auth**: `sigv4`
- **Signature**: `def publish_package_version(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, x_amz_content_sha256: str, *, domain_owner: str | None = None, namespace: str | None = None, unfinished: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`, `asset`, `x_amz_content_sha256`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `asset` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `unfinished` — query · `x_amz_content_sha256` — header `x-amz-content-sha256` · `body` — JSON body
- **Returns (parsed)**: `PublishPackageVersionResult`
- **Returns (raw)**: `ApiResult[PublishPackageVersionResult, PublishPackageVersionErrorBody]`
- **Error**: `PublishPackageVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `PublishPackageVersionResult` | `amazon_codeartifact/models/publish_package_version_result.py` |
| `PublishPackageVersionErrorBody` | `amazon_codeartifact/errors/publish_package_version_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.put_package_origin_configuration

- **Route**: `POST /v1/package`
- **Auth**: `sigv4`
- **Signature**: `def put_package_origin_configuration(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageRequest | V1PackageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `body` — JSON body
- **Returns (parsed)**: `PutPackageOriginConfigurationResult`
- **Returns (raw)**: `ApiResult[PutPackageOriginConfigurationResult, PutPackageOriginConfigurationErrorBody]`
- **Error**: `PutPackageOriginConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `V1PackageRequest` | `amazon_codeartifact/models/v1_package_request.py` |
| `V1PackageRequestDict` | `amazon_codeartifact/models/v1_package_request.py` |
| `PutPackageOriginConfigurationResult` | `amazon_codeartifact/models/put_package_origin_configuration_result.py` |
| `PutPackageOriginConfigurationErrorBody` | `amazon_codeartifact/errors/put_package_origin_configuration_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.package.update_package_versions_status

- **Route**: `POST /v1/package/versions/update_status`
- **Auth**: `sigv4`
- **Signature**: `def update_package_versions_status(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `body` — JSON body
- **Returns (parsed)**: `UpdatePackageVersionsStatusResult`
- **Returns (raw)**: `ApiResult[UpdatePackageVersionsStatusResult, UpdatePackageVersionsStatusErrorBody]`
- **Error**: `UpdatePackageVersionsStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `V1PackageVersionsUpdateStatusRequest` | `amazon_codeartifact/models/v1_package_versions_update_status_request.py` |
| `V1PackageVersionsUpdateStatusRequestDict` | `amazon_codeartifact/models/v1_package_versions_update_status_request.py` |
| `UpdatePackageVersionsStatusResult` | `amazon_codeartifact/models/update_package_versions_status_result.py` |
| `UpdatePackageVersionsStatusErrorBody` | `amazon_codeartifact/errors/update_package_versions_status_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

