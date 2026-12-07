<!-- Generated file — do not edit; regenerated with the SDK. -->

# Packages — operations

Accessor: `client.packages` · Source: `amazon_codeartifact/apis/packages.py` · 15 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.packages.copy_package_versions2

- **Route**: `POST /v1/package/versions/copy`
- **Auth**: `sigv4`
- **Signature**: `def copy_package_versions2(domain: str, source_repository: str, destination_repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `source_repository`, `destination_repository`, `format_`, `package`
- **Params**: `domain` — query · `source_repository` — query `source-repository` · `destination_repository` — query `destination-repository` · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `body` — JSON body
- **Returns (parsed)**: `CopyPackageVersionsResult`
- **Returns (raw)**: `ApiResult[CopyPackageVersionsResult, CopyPackageVersions2ErrorBody]`
- **Error**: `CopyPackageVersions2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `V1PackageVersionsCopyRequest` | `amazon_codeartifact/models/v1_package_versions_copy_request.py` |
| `V1PackageVersionsCopyRequestDict` | `amazon_codeartifact/models/v1_package_versions_copy_request.py` |
| `CopyPackageVersionsResult` | `amazon_codeartifact/models/copy_package_versions_result.py` |
| `CopyPackageVersions2ErrorBody` | `amazon_codeartifact/errors/copy_package_versions2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.delete_package2

- **Route**: `DELETE /v1/package`
- **Auth**: `sigv4`
- **Signature**: `def delete_package2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query
- **Returns (parsed)**: `DeletePackageResult`
- **Returns (raw)**: `ApiResult[DeletePackageResult, DeletePackage2ErrorBody]`
- **Error**: `DeletePackage2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `DeletePackageResult` | `amazon_codeartifact/models/delete_package_result.py` |
| `DeletePackage2ErrorBody` | `amazon_codeartifact/errors/delete_package2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.delete_package_versions2

- **Route**: `POST /v1/package/versions/delete`
- **Auth**: `sigv4`
- **Signature**: `def delete_package_versions2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `body` — JSON body
- **Returns (parsed)**: `DeletePackageVersionsResult`
- **Returns (raw)**: `ApiResult[DeletePackageVersionsResult, DeletePackageVersions2ErrorBody]`
- **Error**: `DeletePackageVersions2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `V1PackageVersionsDeleteRequest` | `amazon_codeartifact/models/v1_package_versions_delete_request.py` |
| `V1PackageVersionsDeleteRequestDict` | `amazon_codeartifact/models/v1_package_versions_delete_request.py` |
| `DeletePackageVersionsResult` | `amazon_codeartifact/models/delete_package_versions_result.py` |
| `DeletePackageVersions2ErrorBody` | `amazon_codeartifact/errors/delete_package_versions2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.describe_package2

- **Route**: `GET /v1/package`
- **Auth**: `sigv4`
- **Signature**: `def describe_package2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query
- **Returns (parsed)**: `DescribePackageResult`
- **Returns (raw)**: `ApiResult[DescribePackageResult, DescribePackage2ErrorBody]`
- **Error**: `DescribePackage2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `DescribePackageResult` | `amazon_codeartifact/models/describe_package_result.py` |
| `DescribePackage2ErrorBody` | `amazon_codeartifact/errors/describe_package2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.describe_package_version2

- **Route**: `GET /v1/package/version`
- **Auth**: `sigv4`
- **Signature**: `def describe_package_version2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `domain_owner` — query `domain-owner` · `namespace` — query
- **Returns (parsed)**: `DescribePackageVersionResult`
- **Returns (raw)**: `ApiResult[DescribePackageVersionResult, DescribePackageVersion2ErrorBody]`
- **Error**: `DescribePackageVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `DescribePackageVersionResult` | `amazon_codeartifact/models/describe_package_version_result.py` |
| `DescribePackageVersion2ErrorBody` | `amazon_codeartifact/errors/describe_package_version2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.dispose_package_versions2

- **Route**: `POST /v1/package/versions/dispose`
- **Auth**: `sigv4`
- **Signature**: `def dispose_package_versions2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `body` — JSON body
- **Returns (parsed)**: `DisposePackageVersionsResult`
- **Returns (raw)**: `ApiResult[DisposePackageVersionsResult, DisposePackageVersions2ErrorBody]`
- **Error**: `DisposePackageVersions2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `V1PackageVersionsDisposeRequest` | `amazon_codeartifact/models/v1_package_versions_dispose_request.py` |
| `V1PackageVersionsDisposeRequestDict` | `amazon_codeartifact/models/v1_package_versions_dispose_request.py` |
| `DisposePackageVersionsResult` | `amazon_codeartifact/models/dispose_package_versions_result.py` |
| `DisposePackageVersions2ErrorBody` | `amazon_codeartifact/errors/dispose_package_versions2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.get_package_version_asset2

- **Route**: `GET /v1/package/version/asset`
- **Auth**: `sigv4`
- **Signature**: `def get_package_version_asset2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, *, domain_owner: str | None = None, namespace: str | None = None, revision: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`, `asset`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `asset` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `revision` — query
- **Returns (parsed)**: `GetPackageVersionAssetResult`
- **Returns (raw)**: `ApiResult[GetPackageVersionAssetResult, GetPackageVersionAsset2ErrorBody]`
- **Error**: `GetPackageVersionAsset2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `GetPackageVersionAssetResult` | `amazon_codeartifact/models/get_package_version_asset_result.py` |
| `GetPackageVersionAsset2ErrorBody` | `amazon_codeartifact/errors/get_package_version_asset2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.get_package_version_readme2

- **Route**: `GET /v1/package/version/readme`
- **Auth**: `sigv4`
- **Signature**: `def get_package_version_readme2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `domain_owner` — query `domain-owner` · `namespace` — query
- **Returns (parsed)**: `GetPackageVersionReadmeResult`
- **Returns (raw)**: `ApiResult[GetPackageVersionReadmeResult, GetPackageVersionReadme2ErrorBody]`
- **Error**: `GetPackageVersionReadme2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `GetPackageVersionReadmeResult` | `amazon_codeartifact/models/get_package_version_readme_result.py` |
| `GetPackageVersionReadme2ErrorBody` | `amazon_codeartifact/errors/get_package_version_readme2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.list_package_version_assets2

- **Route**: `POST /v1/package/version/assets`
- **Auth**: `sigv4`
- **Signature**: `def list_package_version_assets2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListPackageVersionAssetsResult`
- **Returns (raw)**: `ApiResult[ListPackageVersionAssetsResult, ListPackageVersionAssets2ErrorBody]`
- **Error**: `ListPackageVersionAssets2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `ListPackageVersionAssetsResult` | `amazon_codeartifact/models/list_package_version_assets_result.py` |
| `ListPackageVersionAssets2ErrorBody` | `amazon_codeartifact/errors/list_package_version_assets2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.list_package_version_dependencies2

- **Route**: `POST /v1/package/version/dependencies`
- **Auth**: `sigv4`
- **Signature**: `def list_package_version_dependencies2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, *, domain_owner: str | None = None, namespace: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `next_token` — query `next-token`
- **Returns (parsed)**: `ListPackageVersionDependenciesResult`
- **Returns (raw)**: `ApiResult[ListPackageVersionDependenciesResult, ListPackageVersionDependencies2ErrorBody]`
- **Error**: `ListPackageVersionDependencies2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `ListPackageVersionDependenciesResult` | `amazon_codeartifact/models/list_package_version_dependencies_result.py` |
| `ListPackageVersionDependencies2ErrorBody` | `amazon_codeartifact/errors/list_package_version_dependencies2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.list_package_versions2

- **Route**: `POST /v1/package/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_package_versions2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, status: StatusListPackageVersionsOrStr | None = None, sort_by: SortByOrStr | None = None, max_results: int | None = None, next_token: str | None = None, origin_type: OriginTypeListPackageVersionsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `status` — query · `sort_by` — query `sortBy` · `max_results` — query `max-results` · `next_token` — query `next-token` · `origin_type` — query `originType`
- **Returns (parsed)**: `ListPackageVersionsResult`
- **Returns (raw)**: `ApiResult[ListPackageVersionsResult, ListPackageVersions2ErrorBody]`
- **Error**: `ListPackageVersions2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `StatusListPackageVersionsOrStr` | `amazon_codeartifact/models/enums/status_list_package_versions.py` |
| `SortByOrStr` | `amazon_codeartifact/models/enums/sort_by.py` |
| `OriginTypeListPackageVersionsOrStr` | `amazon_codeartifact/models/enums/origin_type_list_package_versions.py` |
| `ListPackageVersionsResult` | `amazon_codeartifact/models/list_package_versions_result.py` |
| `ListPackageVersions2ErrorBody` | `amazon_codeartifact/errors/list_package_versions2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.list_packages

- **Route**: `POST /v1/packages`
- **Auth**: `sigv4`
- **Signature**: `def list_packages(domain: str, repository: str, *, domain_owner: str | None = None, format_: FormatVariantKdcpcjOrStr | None = None, namespace: str | None = None, package_prefix: str | None = None, max_results: int | None = None, next_token: str | None = None, publish: PublishListPackagesOrStr | None = None, upstream: UpstreamListPackagesOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`
- **Params**: `domain` — query · `repository` — query · `domain_owner` — query `domain-owner` · `format_` — query `format` · `namespace` — query · `package_prefix` — query `package-prefix` · `max_results` — query `max-results` · `next_token` — query `next-token` · `publish` — query · `upstream` — query
- **Returns (parsed)**: `ListPackagesResult`
- **Returns (raw)**: `ApiResult[ListPackagesResult, ListPackagesErrorBody]`
- **Error**: `ListPackagesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `PublishListPackagesOrStr` | `amazon_codeartifact/models/enums/publish_list_packages.py` |
| `UpstreamListPackagesOrStr` | `amazon_codeartifact/models/enums/upstream_list_packages.py` |
| `ListPackagesResult` | `amazon_codeartifact/models/list_packages_result.py` |
| `ListPackagesErrorBody` | `amazon_codeartifact/errors/list_packages_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.publish_package_version2

- **Route**: `POST /v1/package/version/publish`
- **Auth**: `sigv4`
- **Signature**: `def publish_package_version2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, version: str, asset: str, x_amz_content_sha256: str, *, domain_owner: str | None = None, namespace: str | None = None, unfinished: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`, `version`, `asset`, `x_amz_content_sha256`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `version` — query · `asset` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `unfinished` — query · `x_amz_content_sha256` — header `x-amz-content-sha256` · `body` — JSON body
- **Returns (parsed)**: `PublishPackageVersionResult`
- **Returns (raw)**: `ApiResult[PublishPackageVersionResult, PublishPackageVersion2ErrorBody]`
- **Error**: `PublishPackageVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `PublishPackageVersionResult` | `amazon_codeartifact/models/publish_package_version_result.py` |
| `PublishPackageVersion2ErrorBody` | `amazon_codeartifact/errors/publish_package_version2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeartifact/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.put_package_origin_configuration2

- **Route**: `POST /v1/package`
- **Auth**: `sigv4`
- **Signature**: `def put_package_origin_configuration2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageRequest | V1PackageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `body` — JSON body
- **Returns (parsed)**: `PutPackageOriginConfigurationResult`
- **Returns (raw)**: `ApiResult[PutPackageOriginConfigurationResult, PutPackageOriginConfiguration2ErrorBody]`
- **Error**: `PutPackageOriginConfiguration2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `V1PackageRequest` | `amazon_codeartifact/models/v1_package_request.py` |
| `V1PackageRequestDict` | `amazon_codeartifact/models/v1_package_request.py` |
| `PutPackageOriginConfigurationResult` | `amazon_codeartifact/models/put_package_origin_configuration_result.py` |
| `PutPackageOriginConfiguration2ErrorBody` | `amazon_codeartifact/errors/put_package_origin_configuration2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

### client.packages.update_package_versions_status2

- **Route**: `POST /v1/package/versions/update_status`
- **Auth**: `sigv4`
- **Signature**: `def update_package_versions_status2(domain: str, repository: str, format_: FormatVariantKdcpcjOrStr, package: str, *, domain_owner: str | None = None, namespace: str | None = None, body: V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`, `repository`, `format_`, `package`
- **Params**: `domain` — query · `repository` — query · `format_` — query `format` · `package` — query · `domain_owner` — query `domain-owner` · `namespace` — query · `body` — JSON body
- **Returns (parsed)**: `UpdatePackageVersionsStatusResult`
- **Returns (raw)**: `ApiResult[UpdatePackageVersionsStatusResult, UpdatePackageVersionsStatus2ErrorBody]`
- **Error**: `UpdatePackageVersionsStatus2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantKdcpcjOrStr` | `amazon_codeartifact/models/enums/format_variant_kdcpcj.py` |
| `V1PackageVersionsUpdateStatusRequest` | `amazon_codeartifact/models/v1_package_versions_update_status_request.py` |
| `V1PackageVersionsUpdateStatusRequestDict` | `amazon_codeartifact/models/v1_package_versions_update_status_request.py` |
| `UpdatePackageVersionsStatusResult` | `amazon_codeartifact/models/update_package_versions_status_result.py` |
| `UpdatePackageVersionsStatus2ErrorBody` | `amazon_codeartifact/errors/update_package_versions_status2_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeartifact/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

