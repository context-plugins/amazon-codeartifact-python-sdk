from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.copy_package_versions2_error import CopyPackageVersions2ErrorBody, copy_package_versions2_error_mapper
from ..errors.delete_package2_error import DeletePackage2ErrorBody, delete_package2_error_mapper
from ..errors.delete_package_versions2_error import (
    DeletePackageVersions2ErrorBody,
    delete_package_versions2_error_mapper,
)
from ..errors.describe_package2_error import DescribePackage2ErrorBody, describe_package2_error_mapper
from ..errors.describe_package_version2_error import (
    DescribePackageVersion2ErrorBody,
    describe_package_version2_error_mapper,
)
from ..errors.dispose_package_versions2_error import (
    DisposePackageVersions2ErrorBody,
    dispose_package_versions2_error_mapper,
)
from ..errors.get_package_version_asset2_error import (
    GetPackageVersionAsset2ErrorBody,
    get_package_version_asset2_error_mapper,
)
from ..errors.get_package_version_readme2_error import (
    GetPackageVersionReadme2ErrorBody,
    get_package_version_readme2_error_mapper,
)
from ..errors.list_package_version_assets2_error import (
    ListPackageVersionAssets2ErrorBody,
    list_package_version_assets2_error_mapper,
)
from ..errors.list_package_version_dependencies2_error import (
    ListPackageVersionDependencies2ErrorBody,
    list_package_version_dependencies2_error_mapper,
)
from ..errors.list_package_versions2_error import ListPackageVersions2ErrorBody, list_package_versions2_error_mapper
from ..errors.list_packages_error import ListPackagesErrorBody, list_packages_error_mapper
from ..errors.publish_package_version2_error import (
    PublishPackageVersion2ErrorBody,
    publish_package_version2_error_mapper,
)
from ..errors.put_package_origin_configuration2_error import (
    PutPackageOriginConfiguration2ErrorBody,
    put_package_origin_configuration2_error_mapper,
)
from ..errors.update_package_versions_status2_error import (
    UpdatePackageVersionsStatus2ErrorBody,
    update_package_versions_status2_error_mapper,
)
from ..models.copy_package_versions_result import CopyPackageVersionsResult
from ..models.delete_package_result import DeletePackageResult
from ..models.delete_package_versions_result import DeletePackageVersionsResult
from ..models.describe_package_result import DescribePackageResult
from ..models.describe_package_version_result import DescribePackageVersionResult
from ..models.dispose_package_versions_result import DisposePackageVersionsResult
from ..models.enums.format_variant_kdcpcj import FormatVariantKdcpcjOrStr
from ..models.enums.origin_type_list_package_versions import OriginTypeListPackageVersionsOrStr
from ..models.enums.publish_list_packages import PublishListPackagesOrStr
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.status_list_package_versions import StatusListPackageVersionsOrStr
from ..models.enums.upstream_list_packages import UpstreamListPackagesOrStr
from ..models.get_package_version_asset_result import GetPackageVersionAssetResult
from ..models.get_package_version_readme_result import GetPackageVersionReadmeResult
from ..models.list_package_version_assets_result import ListPackageVersionAssetsResult
from ..models.list_package_version_dependencies_result import ListPackageVersionDependenciesResult
from ..models.list_package_versions_result import ListPackageVersionsResult
from ..models.list_packages_result import ListPackagesResult
from ..models.publish_package_version_result import PublishPackageVersionResult
from ..models.put_package_origin_configuration_result import PutPackageOriginConfigurationResult
from ..models.update_package_versions_status_result import UpdatePackageVersionsStatusResult
from ..models.v1_package_request import V1PackageRequest, V1PackageRequestDict
from ..models.v1_package_versions_copy_request import V1PackageVersionsCopyRequest, V1PackageVersionsCopyRequestDict
from ..models.v1_package_versions_delete_request import (
    V1PackageVersionsDeleteRequest,
    V1PackageVersionsDeleteRequestDict,
)
from ..models.v1_package_versions_dispose_request import (
    V1PackageVersionsDisposeRequest,
    V1PackageVersionsDisposeRequestDict,
)
from ..models.v1_package_versions_update_status_request import (
    V1PackageVersionsUpdateStatusRequest,
    V1PackageVersionsUpdateStatusRequestDict,
)
from ..server.server import Server


class Packages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PackagesWithRawResponse(client, server, auth)

    def copy_package_versions2(
        self,
        domain: str,
        source_repository: str,
        destination_repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CopyPackageVersionsResult:
        """Copies package versions from one repository to another repository in the same domain. You must specify
        versions or versionRevisions. You cannot specify both.

        Args:
            domain: The name of the domain that contains the source and destination repositories.
            source_repository: The name of the repository that contains the package versions to be copied.
            destination_repository: The name of the repository into which package versions are copied.
            format_: The format of the package versions to be copied.
            package: The name of the package that contains the versions to be copied.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be copied. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when copying package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.copy_package_versions2(
                domain,
                source_repository,
                destination_repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                body=body,
                request_options=request_options,
            ),
        )

    def delete_package2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeletePackageResult:
        """Deletes a package and all associated package versions. A deleted package cannot be restored. To delete one or
        more package versions, use the DeletePackageVersions API.

        Args:
            domain: The name of the domain that contains the package to delete.
            repository: The name of the repository that contains the package to delete.
            format_: The format of the requested package to delete.
            package: The name of the package to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package to delete. The package component that specifies its namespace
                depends on its type. For example: The namespace is required when deleting packages of the following
                formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of
                an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_package2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                request_options=request_options,
            ),
        )

    def delete_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeletePackageVersionsResult:
        """Deletes one or more versions of a package. A deleted package version cannot be restored in your repository.
        If you want to remove a package version from your repository and be able to restore it later, set its status to
        Archived. Archived packages cannot be downloaded from a repository and don't show up with list package APIs (for
        example, ListPackageVersions), but you can restore them using UpdatePackageVersionsStatus.

        Args:
            domain: The name of the domain that contains the package to delete.
            repository: The name of the repository that contains the package versions to delete.
            format_: The format of the package versions to delete.
            package: The name of the package with the versions to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be deleted. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when deleting package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_package_versions2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                body=body,
                request_options=request_options,
            ),
        )

    def describe_package2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribePackageResult:
        """Returns a PackageDescription object that contains information about the requested package.

        Args:
            domain: The name of the domain that contains the repository that contains the package.
            repository: The name of the repository that contains the requested package.
            format_: A format that specifies the type of the requested package.
            package: The name of the requested package.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the requested package. The package component that specifies its namespace
                depends on its type. For example: The namespace is required when requesting packages of the following
                formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of
                an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_package2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                request_options=request_options,
            ),
        )

    def describe_package_version2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribePackageVersionResult:
        """Returns a PackageVersionDescription object that contains information about the requested package version.

        Args:
            domain: The name of the domain that contains the repository that contains the package version.
            repository: The name of the repository that contains the package version.
            format_: A format that specifies the type of the requested package version.
            package: The name of the requested package version.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the requested package version. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when requesting package versions
                of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId.
                The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_package_version2(
                domain,
                repository,
                format_,
                package,
                version,
                domain_owner=domain_owner,
                namespace=namespace,
                request_options=request_options,
            ),
        )

    def dispose_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisposePackageVersionsResult:
        """Deletes the assets in package versions and sets the package versions' status to Disposed. A disposed package
        version cannot be restored in your repository because its assets are deleted. To view all disposed package
        versions in a repository, use ListPackageVersions and set the status parameter to Disposed. To view information
        about a disposed package version, use DescribePackageVersion.

        Args:
            domain: The name of the domain that contains the repository you want to dispose.
            repository: The name of the repository that contains the package versions you want to dispose.
            format_: A format that specifies the type of package versions you want to dispose.
            package: The name of the package with the versions you want to dispose.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be disposed. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when disposing package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.dispose_package_versions2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                body=body,
                request_options=request_options,
            ),
        )

    def get_package_version_asset2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        asset: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPackageVersionAssetResult:
        """Returns an asset (or file) that is in a package. For example, for a Maven package version, use
        GetPackageVersionAsset to download a JAR file, a POM file, or any other assets in the package version.

        Args:
            domain: The name of the domain that contains the repository that contains the package version with the
                requested asset.
            repository: The repository that contains the package version with the requested asset.
            format_: A format that specifies the type of the package version with the requested asset file.
            package: The name of the package that contains the requested asset.
            version: A string that contains the package version (for example, 3.5.2).
            asset: The name of the requested asset.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested asset file. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when requesting
                assets from package versions of the following formats: Maven Swift generic The namespace of a Maven
                package version is its groupId. The namespace of an npm or Swift package version is its scope. The
                namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not
                contain a corresponding component, package versions of those formats do not have a namespace.
            revision: The name of the package version revision that contains the requested asset.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_package_version_asset2(
                domain,
                repository,
                format_,
                package,
                version,
                asset,
                domain_owner=domain_owner,
                namespace=namespace,
                revision=revision,
                request_options=request_options,
            ),
        )

    def get_package_version_readme2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPackageVersionReadmeResult:
        """Gets the readme file or descriptive text for a package version. The returned text might contain formatting.
        For example, it might contain formatting for Markdown or reStructuredText.

        Args:
            domain: The name of the domain that contains the repository that contains the package version with the
                requested readme file.
            repository: The repository that contains the package with the requested readme file.
            format_: A format that specifies the type of the package version with the requested readme file.
            package: The name of the package version that contains the requested readme file.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested readme file. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when requesting the
                readme from package versions of the following formats: Maven Swift generic The namespace of a Maven
                package version is its groupId. The namespace of an npm or Swift package version is its scope. The
                namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not
                contain a corresponding component, package versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_package_version_readme2(
                domain,
                repository,
                format_,
                package,
                version,
                domain_owner=domain_owner,
                namespace=namespace,
                request_options=request_options,
            ),
        )

    def list_package_version_assets2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPackageVersionAssetsResult:
        """Returns a list of AssetSummary objects for assets in a package version.

        Args:
            domain: The name of the domain that contains the repository associated with the package version assets.
            repository: The name of the repository that contains the package that contains the requested package version
                assets.
            format_: The format of the package that contains the requested package version assets.
            package: The name of the package that contains the requested package version assets.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version that contains the requested package version assets. The
                package component that specifies its namespace depends on its type. For example: The namespace is
                required requesting assets from package versions of the following formats: Maven Swift generic The
                namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is
                its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package
                versions do not contain a corresponding component, package versions of those formats do not have a nam
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_package_version_assets2(
                domain,
                repository,
                format_,
                package,
                version,
                domain_owner=domain_owner,
                namespace=namespace,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_package_version_dependencies2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPackageVersionDependenciesResult:
        """Returns the direct dependencies for a package version. The dependencies are returned as PackageDependency
        objects. CodeArtifact extracts the dependencies for a package version from the metadata file for the package
        format (for example, the package.json file for npm packages and the pom.xml file for Maven). Any package version
        dependencies that are not listed in the configuration file are not returned.

        Args:
            domain: The name of the domain that contains the repository that contains the requested package version
                dependencies.
            repository: The name of the repository that contains the requested package version.
            format_: The format of the package with the requested dependencies.
            package: The name of the package versions' package.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested dependencies. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when listing
                dependencies from package versions of the following formats: Maven The namespace of a Maven package
                version is its groupId. The namespace of an npm package version is its scope. Python and NuGet package
                versions do not contain a corresponding component, package versions of those formats do not have a
                namespace.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_package_version_dependencies2(
                domain,
                repository,
                format_,
                package,
                version,
                domain_owner=domain_owner,
                namespace=namespace,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        status: StatusListPackageVersionsOrStr | None = None,
        sort_by: SortByOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        origin_type: OriginTypeListPackageVersionsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPackageVersionsResult:
        """Returns a list of PackageVersionSummary objects for package versions in a repository that match the request
        parameters. Package versions of all statuses will be returned by default when calling list-package-versions with
        no --status parameter.

        Args:
            domain: The name of the domain that contains the repository that contains the requested package versions.
            repository: The name of the repository that contains the requested package versions.
            format_: The format of the package versions you want to list.
            package: The name of the package for which you want to request package versions.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package that contains the requested package versions. The package component
                that specifies its namespace depends on its type. For example: The namespace is required when deleting
                package versions of the following formats: Maven Swift generic The namespace of a Maven package version
                is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a
                generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a
                corresponding component, package versions of those formats do not have a namespace.
            status: A string that filters the requested package versions by status.
            sort_by: How to sort the requested list of package versions.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            origin_type: The originType used to filter package versions. Only package versions with the provided
                originType will be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_package_versions2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                status=status,
                sort_by=sort_by,
                max_results=max_results,
                next_token=next_token,
                origin_type=origin_type,
                request_options=request_options,
            ),
        )

    def list_packages(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        format_: FormatVariantKdcpcjOrStr | None = None,
        namespace: str | None = None,
        package_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        publish: PublishListPackagesOrStr | None = None,
        upstream: UpstreamListPackagesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPackagesResult:
        """Returns a list of PackageSummary objects for packages in a repository that match the request parameters.

        Args:
            domain: The name of the domain that contains the repository that contains the requested packages.
            repository: The name of the repository that contains the requested packages.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            format_: The format used to filter requested packages. Only packages from the provided format will be
                returned.
            namespace: The namespace prefix used to filter requested packages. Only packages with a namespace that
                starts with the provided string value are returned. Note that although this option is called --namespace
                and not --namespace-prefix, it has prefix-matching behavior. Each package format uses namespace as
                follows: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift
                package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby,
                and Cargo package versions do not contain a corresponding component, package versions of those format
            package_prefix: A prefix used to filter requested packages. Only packages with names that start with
                packagePrefix are returned.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            publish: The value of the Publish package origin control restriction used to filter requested packages. Only
                packages with the provided restriction are returned. For more information, see
                PackageOriginRestrictions.
            upstream: The value of the Upstream package origin control restriction used to filter requested packages.
                Only packages with the provided restriction are returned. For more information, see
                PackageOriginRestrictions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_packages(
                domain,
                repository,
                domain_owner=domain_owner,
                format_=format_,
                namespace=namespace,
                package_prefix=package_prefix,
                max_results=max_results,
                next_token=next_token,
                publish=publish,
                upstream=upstream,
                request_options=request_options,
            ),
        )

    def publish_package_version2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        asset: str,
        x_amz_content_sha256: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        unfinished: bool | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PublishPackageVersionResult:
        """Creates a new package version containing one or more assets (or files). The unfinished flag can be used to
        keep the package version in the Unfinished state until all of its assets have been uploaded (see Package version
        status in the CodeArtifact user guide). To set the package version’s status to Published, omit the unfinished
        flag when uploading the final asset, or set the status using UpdatePackageVersionStatus. Once a package
        version’s status is set to Published, it cannot change back to Unfinished. Only generic packages can be
        published using this API. For more information, see Using generic packages in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain that contains the repository that contains the package version to publish.
            repository: The name of the repository that the package version will be published to.
            format_: A format that specifies the type of the package version with the requested asset file. The only
                supported value is generic.
            package: The name of the package version to publish.
            version: The package version to publish (for example, 3.5.2).
            asset: The name of the asset to publish. Asset names can include Unicode letters and numbers, and the
                following special characters: ~ ! @ ^ & ( ) - `` _ + [ ] { } ; , . ``
            x_amz_content_sha256: The SHA256 hash of the assetContent to publish. This value must be calculated by the
                caller and provided with the request (see Publishing a generic package in the CodeArtifact User Guide).
                This value is used as an integrity check to verify that the assetContent has not changed after it was
                originally sent.
            domain_owner: The 12-digit account number of the AWS account that owns the domain. It does not include
                dashes or spaces.
            namespace: The namespace of the package version to publish.
            unfinished: Specifies whether the package version should remain in the unfinished state. If omitted, the
                package version status will be set to Published (see Package version status in the CodeArtifact User
                Guide). Valid values: unfinished
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.publish_package_version2(
                domain,
                repository,
                format_,
                package,
                version,
                asset,
                x_amz_content_sha256,
                domain_owner=domain_owner,
                namespace=namespace,
                unfinished=unfinished,
                body=body,
                request_options=request_options,
            ),
        )

    def put_package_origin_configuration2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageRequest | V1PackageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutPackageOriginConfigurationResult:
        """Sets the package origin configuration for a package. The package origin configuration determines how new
        versions of a package can be added to a repository. You can allow or block direct publishing of new package
        versions, or ingestion and retaining of new package versions from an external connection or upstream source. For
        more information about package origin controls and configuration, see Editing package origin controls in the
        CodeArtifact User Guide. PutPackageOriginConfiguration can be called on a package that doesn't yet exist in the
        repository. When called on a package that does not exist, a package is created in the repository with no
        versions and the requested restrictions are set on the package. This can be used to preemptively block ingesting
        or retaining any versions from external connections or upstream repositories, or to block publishing any
        versions of the package into the repository before connecting any package managers or publishers to the
        repository.

        Args:
            domain: The name of the domain that contains the repository that contains the package.
            repository: The name of the repository that contains the package.
            format_: A format that specifies the type of the package to be updated.
            package: The name of the package to be updated.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package to be updated. The package component that specifies its namespace
                depends on its type. For example: The namespace of a Maven package version is its groupId. The namespace
                of an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.put_package_origin_configuration2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                body=body,
                request_options=request_options,
            ),
        )

    def update_package_versions_status2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePackageVersionsStatusResult:
        """Updates the status of one or more versions of a package. Using UpdatePackageVersionsStatus, you can update
        the status of package versions to Archived, Published, or Unlisted. To set the status of a package version to
        Disposed, use DisposePackageVersions.

        Args:
            domain: The name of the domain that contains the repository that contains the package versions with a status
                to be updated.
            repository: The repository that contains the package versions with the status you want to update.
            format_: A format that specifies the type of the package with the statuses to update.
            package: The name of the package with the version statuses to update.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version to be updated. The package component that specifies its
                namespace depends on its type. For example: The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_package_versions_status2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> PackagesWithRawResponse:
        return self._with_raw_response


class AsyncPackages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPackagesWithRawResponse(client, server, auth)

    async def copy_package_versions2(
        self,
        domain: str,
        source_repository: str,
        destination_repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CopyPackageVersionsResult:
        """Copies package versions from one repository to another repository in the same domain. You must specify
        versions or versionRevisions. You cannot specify both.

        Args:
            domain: The name of the domain that contains the source and destination repositories.
            source_repository: The name of the repository that contains the package versions to be copied.
            destination_repository: The name of the repository into which package versions are copied.
            format_: The format of the package versions to be copied.
            package: The name of the package that contains the versions to be copied.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be copied. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when copying package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.copy_package_versions2(
                domain,
                source_repository,
                destination_repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                body=body,
                request_options=request_options,
            ),
        )

    async def delete_package2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeletePackageResult:
        """Deletes a package and all associated package versions. A deleted package cannot be restored. To delete one or
        more package versions, use the DeletePackageVersions API.

        Args:
            domain: The name of the domain that contains the package to delete.
            repository: The name of the repository that contains the package to delete.
            format_: The format of the requested package to delete.
            package: The name of the package to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package to delete. The package component that specifies its namespace
                depends on its type. For example: The namespace is required when deleting packages of the following
                formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of
                an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_package2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                request_options=request_options,
            ),
        )

    async def delete_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeletePackageVersionsResult:
        """Deletes one or more versions of a package. A deleted package version cannot be restored in your repository.
        If you want to remove a package version from your repository and be able to restore it later, set its status to
        Archived. Archived packages cannot be downloaded from a repository and don't show up with list package APIs (for
        example, ListPackageVersions), but you can restore them using UpdatePackageVersionsStatus.

        Args:
            domain: The name of the domain that contains the package to delete.
            repository: The name of the repository that contains the package versions to delete.
            format_: The format of the package versions to delete.
            package: The name of the package with the versions to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be deleted. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when deleting package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_package_versions2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                body=body,
                request_options=request_options,
            ),
        )

    async def describe_package2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribePackageResult:
        """Returns a PackageDescription object that contains information about the requested package.

        Args:
            domain: The name of the domain that contains the repository that contains the package.
            repository: The name of the repository that contains the requested package.
            format_: A format that specifies the type of the requested package.
            package: The name of the requested package.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the requested package. The package component that specifies its namespace
                depends on its type. For example: The namespace is required when requesting packages of the following
                formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of
                an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_package2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                request_options=request_options,
            ),
        )

    async def describe_package_version2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribePackageVersionResult:
        """Returns a PackageVersionDescription object that contains information about the requested package version.

        Args:
            domain: The name of the domain that contains the repository that contains the package version.
            repository: The name of the repository that contains the package version.
            format_: A format that specifies the type of the requested package version.
            package: The name of the requested package version.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the requested package version. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when requesting package versions
                of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId.
                The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_package_version2(
                domain,
                repository,
                format_,
                package,
                version,
                domain_owner=domain_owner,
                namespace=namespace,
                request_options=request_options,
            ),
        )

    async def dispose_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisposePackageVersionsResult:
        """Deletes the assets in package versions and sets the package versions' status to Disposed. A disposed package
        version cannot be restored in your repository because its assets are deleted. To view all disposed package
        versions in a repository, use ListPackageVersions and set the status parameter to Disposed. To view information
        about a disposed package version, use DescribePackageVersion.

        Args:
            domain: The name of the domain that contains the repository you want to dispose.
            repository: The name of the repository that contains the package versions you want to dispose.
            format_: A format that specifies the type of package versions you want to dispose.
            package: The name of the package with the versions you want to dispose.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be disposed. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when disposing package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.dispose_package_versions2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                body=body,
                request_options=request_options,
            ),
        )

    async def get_package_version_asset2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        asset: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPackageVersionAssetResult:
        """Returns an asset (or file) that is in a package. For example, for a Maven package version, use
        GetPackageVersionAsset to download a JAR file, a POM file, or any other assets in the package version.

        Args:
            domain: The name of the domain that contains the repository that contains the package version with the
                requested asset.
            repository: The repository that contains the package version with the requested asset.
            format_: A format that specifies the type of the package version with the requested asset file.
            package: The name of the package that contains the requested asset.
            version: A string that contains the package version (for example, 3.5.2).
            asset: The name of the requested asset.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested asset file. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when requesting
                assets from package versions of the following formats: Maven Swift generic The namespace of a Maven
                package version is its groupId. The namespace of an npm or Swift package version is its scope. The
                namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not
                contain a corresponding component, package versions of those formats do not have a namespace.
            revision: The name of the package version revision that contains the requested asset.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_package_version_asset2(
                domain,
                repository,
                format_,
                package,
                version,
                asset,
                domain_owner=domain_owner,
                namespace=namespace,
                revision=revision,
                request_options=request_options,
            ),
        )

    async def get_package_version_readme2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPackageVersionReadmeResult:
        """Gets the readme file or descriptive text for a package version. The returned text might contain formatting.
        For example, it might contain formatting for Markdown or reStructuredText.

        Args:
            domain: The name of the domain that contains the repository that contains the package version with the
                requested readme file.
            repository: The repository that contains the package with the requested readme file.
            format_: A format that specifies the type of the package version with the requested readme file.
            package: The name of the package version that contains the requested readme file.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested readme file. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when requesting the
                readme from package versions of the following formats: Maven Swift generic The namespace of a Maven
                package version is its groupId. The namespace of an npm or Swift package version is its scope. The
                namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not
                contain a corresponding component, package versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_package_version_readme2(
                domain,
                repository,
                format_,
                package,
                version,
                domain_owner=domain_owner,
                namespace=namespace,
                request_options=request_options,
            ),
        )

    async def list_package_version_assets2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPackageVersionAssetsResult:
        """Returns a list of AssetSummary objects for assets in a package version.

        Args:
            domain: The name of the domain that contains the repository associated with the package version assets.
            repository: The name of the repository that contains the package that contains the requested package version
                assets.
            format_: The format of the package that contains the requested package version assets.
            package: The name of the package that contains the requested package version assets.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version that contains the requested package version assets. The
                package component that specifies its namespace depends on its type. For example: The namespace is
                required requesting assets from package versions of the following formats: Maven Swift generic The
                namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is
                its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package
                versions do not contain a corresponding component, package versions of those formats do not have a nam
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_package_version_assets2(
                domain,
                repository,
                format_,
                package,
                version,
                domain_owner=domain_owner,
                namespace=namespace,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_package_version_dependencies2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPackageVersionDependenciesResult:
        """Returns the direct dependencies for a package version. The dependencies are returned as PackageDependency
        objects. CodeArtifact extracts the dependencies for a package version from the metadata file for the package
        format (for example, the package.json file for npm packages and the pom.xml file for Maven). Any package version
        dependencies that are not listed in the configuration file are not returned.

        Args:
            domain: The name of the domain that contains the repository that contains the requested package version
                dependencies.
            repository: The name of the repository that contains the requested package version.
            format_: The format of the package with the requested dependencies.
            package: The name of the package versions' package.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested dependencies. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when listing
                dependencies from package versions of the following formats: Maven The namespace of a Maven package
                version is its groupId. The namespace of an npm package version is its scope. Python and NuGet package
                versions do not contain a corresponding component, package versions of those formats do not have a
                namespace.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_package_version_dependencies2(
                domain,
                repository,
                format_,
                package,
                version,
                domain_owner=domain_owner,
                namespace=namespace,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        status: StatusListPackageVersionsOrStr | None = None,
        sort_by: SortByOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        origin_type: OriginTypeListPackageVersionsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPackageVersionsResult:
        """Returns a list of PackageVersionSummary objects for package versions in a repository that match the request
        parameters. Package versions of all statuses will be returned by default when calling list-package-versions with
        no --status parameter.

        Args:
            domain: The name of the domain that contains the repository that contains the requested package versions.
            repository: The name of the repository that contains the requested package versions.
            format_: The format of the package versions you want to list.
            package: The name of the package for which you want to request package versions.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package that contains the requested package versions. The package component
                that specifies its namespace depends on its type. For example: The namespace is required when deleting
                package versions of the following formats: Maven Swift generic The namespace of a Maven package version
                is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a
                generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a
                corresponding component, package versions of those formats do not have a namespace.
            status: A string that filters the requested package versions by status.
            sort_by: How to sort the requested list of package versions.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            origin_type: The originType used to filter package versions. Only package versions with the provided
                originType will be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_package_versions2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                status=status,
                sort_by=sort_by,
                max_results=max_results,
                next_token=next_token,
                origin_type=origin_type,
                request_options=request_options,
            ),
        )

    async def list_packages(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        format_: FormatVariantKdcpcjOrStr | None = None,
        namespace: str | None = None,
        package_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        publish: PublishListPackagesOrStr | None = None,
        upstream: UpstreamListPackagesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPackagesResult:
        """Returns a list of PackageSummary objects for packages in a repository that match the request parameters.

        Args:
            domain: The name of the domain that contains the repository that contains the requested packages.
            repository: The name of the repository that contains the requested packages.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            format_: The format used to filter requested packages. Only packages from the provided format will be
                returned.
            namespace: The namespace prefix used to filter requested packages. Only packages with a namespace that
                starts with the provided string value are returned. Note that although this option is called --namespace
                and not --namespace-prefix, it has prefix-matching behavior. Each package format uses namespace as
                follows: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift
                package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby,
                and Cargo package versions do not contain a corresponding component, package versions of those format
            package_prefix: A prefix used to filter requested packages. Only packages with names that start with
                packagePrefix are returned.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            publish: The value of the Publish package origin control restriction used to filter requested packages. Only
                packages with the provided restriction are returned. For more information, see
                PackageOriginRestrictions.
            upstream: The value of the Upstream package origin control restriction used to filter requested packages.
                Only packages with the provided restriction are returned. For more information, see
                PackageOriginRestrictions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_packages(
                domain,
                repository,
                domain_owner=domain_owner,
                format_=format_,
                namespace=namespace,
                package_prefix=package_prefix,
                max_results=max_results,
                next_token=next_token,
                publish=publish,
                upstream=upstream,
                request_options=request_options,
            ),
        )

    async def publish_package_version2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        asset: str,
        x_amz_content_sha256: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        unfinished: bool | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PublishPackageVersionResult:
        """Creates a new package version containing one or more assets (or files). The unfinished flag can be used to
        keep the package version in the Unfinished state until all of its assets have been uploaded (see Package version
        status in the CodeArtifact user guide). To set the package version’s status to Published, omit the unfinished
        flag when uploading the final asset, or set the status using UpdatePackageVersionStatus. Once a package
        version’s status is set to Published, it cannot change back to Unfinished. Only generic packages can be
        published using this API. For more information, see Using generic packages in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain that contains the repository that contains the package version to publish.
            repository: The name of the repository that the package version will be published to.
            format_: A format that specifies the type of the package version with the requested asset file. The only
                supported value is generic.
            package: The name of the package version to publish.
            version: The package version to publish (for example, 3.5.2).
            asset: The name of the asset to publish. Asset names can include Unicode letters and numbers, and the
                following special characters: ~ ! @ ^ & ( ) - `` _ + [ ] { } ; , . ``
            x_amz_content_sha256: The SHA256 hash of the assetContent to publish. This value must be calculated by the
                caller and provided with the request (see Publishing a generic package in the CodeArtifact User Guide).
                This value is used as an integrity check to verify that the assetContent has not changed after it was
                originally sent.
            domain_owner: The 12-digit account number of the AWS account that owns the domain. It does not include
                dashes or spaces.
            namespace: The namespace of the package version to publish.
            unfinished: Specifies whether the package version should remain in the unfinished state. If omitted, the
                package version status will be set to Published (see Package version status in the CodeArtifact User
                Guide). Valid values: unfinished
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.publish_package_version2(
                domain,
                repository,
                format_,
                package,
                version,
                asset,
                x_amz_content_sha256,
                domain_owner=domain_owner,
                namespace=namespace,
                unfinished=unfinished,
                body=body,
                request_options=request_options,
            ),
        )

    async def put_package_origin_configuration2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageRequest | V1PackageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutPackageOriginConfigurationResult:
        """Sets the package origin configuration for a package. The package origin configuration determines how new
        versions of a package can be added to a repository. You can allow or block direct publishing of new package
        versions, or ingestion and retaining of new package versions from an external connection or upstream source. For
        more information about package origin controls and configuration, see Editing package origin controls in the
        CodeArtifact User Guide. PutPackageOriginConfiguration can be called on a package that doesn't yet exist in the
        repository. When called on a package that does not exist, a package is created in the repository with no
        versions and the requested restrictions are set on the package. This can be used to preemptively block ingesting
        or retaining any versions from external connections or upstream repositories, or to block publishing any
        versions of the package into the repository before connecting any package managers or publishers to the
        repository.

        Args:
            domain: The name of the domain that contains the repository that contains the package.
            repository: The name of the repository that contains the package.
            format_: A format that specifies the type of the package to be updated.
            package: The name of the package to be updated.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package to be updated. The package component that specifies its namespace
                depends on its type. For example: The namespace of a Maven package version is its groupId. The namespace
                of an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_package_origin_configuration2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                body=body,
                request_options=request_options,
            ),
        )

    async def update_package_versions_status2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePackageVersionsStatusResult:
        """Updates the status of one or more versions of a package. Using UpdatePackageVersionsStatus, you can update
        the status of package versions to Archived, Published, or Unlisted. To set the status of a package version to
        Disposed, use DisposePackageVersions.

        Args:
            domain: The name of the domain that contains the repository that contains the package versions with a status
                to be updated.
            repository: The repository that contains the package versions with the status you want to update.
            format_: A format that specifies the type of the package with the statuses to update.
            package: The name of the package with the version statuses to update.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version to be updated. The package component that specifies its
                namespace depends on its type. For example: The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_package_versions_status2(
                domain,
                repository,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPackagesWithRawResponse:
        return self._with_raw_response


class PackagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def copy_package_versions2(
        self,
        domain: str,
        source_repository: str,
        destination_repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CopyPackageVersionsResult, CopyPackageVersions2ErrorBody]:
        """Copies package versions from one repository to another repository in the same domain. You must specify
        versions or versionRevisions. You cannot specify both.

        Args:
            domain: The name of the domain that contains the source and destination repositories.
            source_repository: The name of the repository that contains the package versions to be copied.
            destination_repository: The name of the repository into which package versions are copied.
            format_: The format of the package versions to be copied.
            package: The name of the package that contains the versions to be copied.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be copied. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when copying package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/versions/copy"),
            query_params=[
                param[str]("domain", domain),
                param[str]("source-repository", source_repository),
                param[str]("destination-repository", destination_repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CopyPackageVersionsResult],
            error_mapper=copy_package_versions2_error_mapper,
            request_options=request_options,
        )

    def delete_package2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePackageResult, DeletePackage2ErrorBody]:
        """Deletes a package and all associated package versions. A deleted package cannot be restored. To delete one or
        more package versions, use the DeletePackageVersions API.

        Args:
            domain: The name of the domain that contains the package to delete.
            repository: The name of the repository that contains the package to delete.
            format_: The format of the requested package to delete.
            package: The name of the package to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package to delete. The package component that specifies its namespace
                depends on its type. For example: The namespace is required when deleting packages of the following
                formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of
                an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/package"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePackageResult],
            error_mapper=delete_package2_error_mapper,
            request_options=request_options,
        )

    def delete_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePackageVersionsResult, DeletePackageVersions2ErrorBody]:
        """Deletes one or more versions of a package. A deleted package version cannot be restored in your repository.
        If you want to remove a package version from your repository and be able to restore it later, set its status to
        Archived. Archived packages cannot be downloaded from a repository and don't show up with list package APIs (for
        example, ListPackageVersions), but you can restore them using UpdatePackageVersionsStatus.

        Args:
            domain: The name of the domain that contains the package to delete.
            repository: The name of the repository that contains the package versions to delete.
            format_: The format of the package versions to delete.
            package: The name of the package with the versions to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be deleted. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when deleting package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/versions/delete"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePackageVersionsResult],
            error_mapper=delete_package_versions2_error_mapper,
            request_options=request_options,
        )

    def describe_package2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribePackageResult, DescribePackage2ErrorBody]:
        """Returns a PackageDescription object that contains information about the requested package.

        Args:
            domain: The name of the domain that contains the repository that contains the package.
            repository: The name of the repository that contains the requested package.
            format_: A format that specifies the type of the requested package.
            package: The name of the requested package.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the requested package. The package component that specifies its namespace
                depends on its type. For example: The namespace is required when requesting packages of the following
                formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of
                an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePackageResult],
            error_mapper=describe_package2_error_mapper,
            request_options=request_options,
        )

    def describe_package_version2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribePackageVersionResult, DescribePackageVersion2ErrorBody]:
        """Returns a PackageVersionDescription object that contains information about the requested package version.

        Args:
            domain: The name of the domain that contains the repository that contains the package version.
            repository: The name of the repository that contains the package version.
            format_: A format that specifies the type of the requested package version.
            package: The name of the requested package version.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the requested package version. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when requesting package versions
                of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId.
                The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package/version"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePackageVersionResult],
            error_mapper=describe_package_version2_error_mapper,
            request_options=request_options,
        )

    def dispose_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisposePackageVersionsResult, DisposePackageVersions2ErrorBody]:
        """Deletes the assets in package versions and sets the package versions' status to Disposed. A disposed package
        version cannot be restored in your repository because its assets are deleted. To view all disposed package
        versions in a repository, use ListPackageVersions and set the status parameter to Disposed. To view information
        about a disposed package version, use DescribePackageVersion.

        Args:
            domain: The name of the domain that contains the repository you want to dispose.
            repository: The name of the repository that contains the package versions you want to dispose.
            format_: A format that specifies the type of package versions you want to dispose.
            package: The name of the package with the versions you want to dispose.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be disposed. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when disposing package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/versions/dispose"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisposePackageVersionsResult],
            error_mapper=dispose_package_versions2_error_mapper,
            request_options=request_options,
        )

    def get_package_version_asset2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        asset: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPackageVersionAssetResult, GetPackageVersionAsset2ErrorBody]:
        """Returns an asset (or file) that is in a package. For example, for a Maven package version, use
        GetPackageVersionAsset to download a JAR file, a POM file, or any other assets in the package version.

        Args:
            domain: The name of the domain that contains the repository that contains the package version with the
                requested asset.
            repository: The repository that contains the package version with the requested asset.
            format_: A format that specifies the type of the package version with the requested asset file.
            package: The name of the package that contains the requested asset.
            version: A string that contains the package version (for example, 3.5.2).
            asset: The name of the requested asset.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested asset file. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when requesting
                assets from package versions of the following formats: Maven Swift generic The namespace of a Maven
                package version is its groupId. The namespace of an npm or Swift package version is its scope. The
                namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not
                contain a corresponding component, package versions of those formats do not have a namespace.
            revision: The name of the package version revision that contains the requested asset.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package/version/asset"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str]("asset", asset),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
                param[str | None]("revision", revision),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPackageVersionAssetResult],
            error_mapper=get_package_version_asset2_error_mapper,
            request_options=request_options,
        )

    def get_package_version_readme2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPackageVersionReadmeResult, GetPackageVersionReadme2ErrorBody]:
        """Gets the readme file or descriptive text for a package version. The returned text might contain formatting.
        For example, it might contain formatting for Markdown or reStructuredText.

        Args:
            domain: The name of the domain that contains the repository that contains the package version with the
                requested readme file.
            repository: The repository that contains the package with the requested readme file.
            format_: A format that specifies the type of the package version with the requested readme file.
            package: The name of the package version that contains the requested readme file.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested readme file. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when requesting the
                readme from package versions of the following formats: Maven Swift generic The namespace of a Maven
                package version is its groupId. The namespace of an npm or Swift package version is its scope. The
                namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not
                contain a corresponding component, package versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package/version/readme"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPackageVersionReadmeResult],
            error_mapper=get_package_version_readme2_error_mapper,
            request_options=request_options,
        )

    def list_package_version_assets2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageVersionAssetsResult, ListPackageVersionAssets2ErrorBody]:
        """Returns a list of AssetSummary objects for assets in a package version.

        Args:
            domain: The name of the domain that contains the repository associated with the package version assets.
            repository: The name of the repository that contains the package that contains the requested package version
                assets.
            format_: The format of the package that contains the requested package version assets.
            package: The name of the package that contains the requested package version assets.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version that contains the requested package version assets. The
                package component that specifies its namespace depends on its type. For example: The namespace is
                required requesting assets from package versions of the following formats: Maven Swift generic The
                namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is
                its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package
                versions do not contain a corresponding component, package versions of those formats do not have a nam
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/version/assets"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPackageVersionAssetsResult],
            error_mapper=list_package_version_assets2_error_mapper,
            request_options=request_options,
        )

    def list_package_version_dependencies2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageVersionDependenciesResult, ListPackageVersionDependencies2ErrorBody]:
        """Returns the direct dependencies for a package version. The dependencies are returned as PackageDependency
        objects. CodeArtifact extracts the dependencies for a package version from the metadata file for the package
        format (for example, the package.json file for npm packages and the pom.xml file for Maven). Any package version
        dependencies that are not listed in the configuration file are not returned.

        Args:
            domain: The name of the domain that contains the repository that contains the requested package version
                dependencies.
            repository: The name of the repository that contains the requested package version.
            format_: The format of the package with the requested dependencies.
            package: The name of the package versions' package.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested dependencies. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when listing
                dependencies from package versions of the following formats: Maven The namespace of a Maven package
                version is its groupId. The namespace of an npm package version is its scope. Python and NuGet package
                versions do not contain a corresponding component, package versions of those formats do not have a
                namespace.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/version/dependencies"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
                param[str | None]("next-token", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPackageVersionDependenciesResult],
            error_mapper=list_package_version_dependencies2_error_mapper,
            request_options=request_options,
        )

    def list_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        status: StatusListPackageVersionsOrStr | None = None,
        sort_by: SortByOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        origin_type: OriginTypeListPackageVersionsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageVersionsResult, ListPackageVersions2ErrorBody]:
        """Returns a list of PackageVersionSummary objects for package versions in a repository that match the request
        parameters. Package versions of all statuses will be returned by default when calling list-package-versions with
        no --status parameter.

        Args:
            domain: The name of the domain that contains the repository that contains the requested package versions.
            repository: The name of the repository that contains the requested package versions.
            format_: The format of the package versions you want to list.
            package: The name of the package for which you want to request package versions.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package that contains the requested package versions. The package component
                that specifies its namespace depends on its type. For example: The namespace is required when deleting
                package versions of the following formats: Maven Swift generic The namespace of a Maven package version
                is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a
                generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a
                corresponding component, package versions of those formats do not have a namespace.
            status: A string that filters the requested package versions by status.
            sort_by: How to sort the requested list of package versions.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            origin_type: The originType used to filter package versions. Only package versions with the provided
                originType will be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/versions"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
                param[StatusListPackageVersionsOrStr | None]("status", status),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
                param[OriginTypeListPackageVersionsOrStr | None]("originType", origin_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPackageVersionsResult],
            error_mapper=list_package_versions2_error_mapper,
            request_options=request_options,
        )

    def list_packages(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        format_: FormatVariantKdcpcjOrStr | None = None,
        namespace: str | None = None,
        package_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        publish: PublishListPackagesOrStr | None = None,
        upstream: UpstreamListPackagesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackagesResult, ListPackagesErrorBody]:
        """Returns a list of PackageSummary objects for packages in a repository that match the request parameters.

        Args:
            domain: The name of the domain that contains the repository that contains the requested packages.
            repository: The name of the repository that contains the requested packages.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            format_: The format used to filter requested packages. Only packages from the provided format will be
                returned.
            namespace: The namespace prefix used to filter requested packages. Only packages with a namespace that
                starts with the provided string value are returned. Note that although this option is called --namespace
                and not --namespace-prefix, it has prefix-matching behavior. Each package format uses namespace as
                follows: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift
                package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby,
                and Cargo package versions do not contain a corresponding component, package versions of those format
            package_prefix: A prefix used to filter requested packages. Only packages with names that start with
                packagePrefix are returned.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            publish: The value of the Publish package origin control restriction used to filter requested packages. Only
                packages with the provided restriction are returned. For more information, see
                PackageOriginRestrictions.
            upstream: The value of the Upstream package origin control restriction used to filter requested packages.
                Only packages with the provided restriction are returned. For more information, see
                PackageOriginRestrictions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/packages"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
                param[FormatVariantKdcpcjOrStr | None]("format", format_),
                param[str | None]("namespace", namespace),
                param[str | None]("package-prefix", package_prefix),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
                param[PublishListPackagesOrStr | None]("publish", publish),
                param[UpstreamListPackagesOrStr | None]("upstream", upstream),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPackagesResult],
            error_mapper=list_packages_error_mapper,
            request_options=request_options,
        )

    def publish_package_version2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        asset: str,
        x_amz_content_sha256: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        unfinished: bool | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PublishPackageVersionResult, PublishPackageVersion2ErrorBody]:
        """Creates a new package version containing one or more assets (or files). The unfinished flag can be used to
        keep the package version in the Unfinished state until all of its assets have been uploaded (see Package version
        status in the CodeArtifact user guide). To set the package version’s status to Published, omit the unfinished
        flag when uploading the final asset, or set the status using UpdatePackageVersionStatus. Once a package
        version’s status is set to Published, it cannot change back to Unfinished. Only generic packages can be
        published using this API. For more information, see Using generic packages in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain that contains the repository that contains the package version to publish.
            repository: The name of the repository that the package version will be published to.
            format_: A format that specifies the type of the package version with the requested asset file. The only
                supported value is generic.
            package: The name of the package version to publish.
            version: The package version to publish (for example, 3.5.2).
            asset: The name of the asset to publish. Asset names can include Unicode letters and numbers, and the
                following special characters: ~ ! @ ^ & ( ) - `` _ + [ ] { } ; , . ``
            x_amz_content_sha256: The SHA256 hash of the assetContent to publish. This value must be calculated by the
                caller and provided with the request (see Publishing a generic package in the CodeArtifact User Guide).
                This value is used as an integrity check to verify that the assetContent has not changed after it was
                originally sent.
            domain_owner: The 12-digit account number of the AWS account that owns the domain. It does not include
                dashes or spaces.
            namespace: The namespace of the package version to publish.
            unfinished: Specifies whether the package version should remain in the unfinished state. If omitted, the
                package version status will be set to Published (see Package version status in the CodeArtifact User
                Guide). Valid values: unfinished
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/version/publish"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str]("asset", asset),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
                param[bool | None]("unfinished", unfinished),
            ],
            headers=[param[str]("x-amz-content-sha256", x_amz_content_sha256), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PublishPackageVersionResult],
            error_mapper=publish_package_version2_error_mapper,
            request_options=request_options,
        )

    def put_package_origin_configuration2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageRequest | V1PackageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutPackageOriginConfigurationResult, PutPackageOriginConfiguration2ErrorBody]:
        """Sets the package origin configuration for a package. The package origin configuration determines how new
        versions of a package can be added to a repository. You can allow or block direct publishing of new package
        versions, or ingestion and retaining of new package versions from an external connection or upstream source. For
        more information about package origin controls and configuration, see Editing package origin controls in the
        CodeArtifact User Guide. PutPackageOriginConfiguration can be called on a package that doesn't yet exist in the
        repository. When called on a package that does not exist, a package is created in the repository with no
        versions and the requested restrictions are set on the package. This can be used to preemptively block ingesting
        or retaining any versions from external connections or upstream repositories, or to block publishing any
        versions of the package into the repository before connecting any package managers or publishers to the
        repository.

        Args:
            domain: The name of the domain that contains the repository that contains the package.
            repository: The name of the repository that contains the package.
            format_: A format that specifies the type of the package to be updated.
            package: The name of the package to be updated.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package to be updated. The package component that specifies its namespace
                depends on its type. For example: The namespace of a Maven package version is its groupId. The namespace
                of an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageRequest | V1PackageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutPackageOriginConfigurationResult],
            error_mapper=put_package_origin_configuration2_error_mapper,
            request_options=request_options,
        )

    def update_package_versions_status2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageVersionsStatusResult, UpdatePackageVersionsStatus2ErrorBody]:
        """Updates the status of one or more versions of a package. Using UpdatePackageVersionsStatus, you can update
        the status of package versions to Archived, Published, or Unlisted. To set the status of a package version to
        Disposed, use DisposePackageVersions.

        Args:
            domain: The name of the domain that contains the repository that contains the package versions with a status
                to be updated.
            repository: The repository that contains the package versions with the status you want to update.
            format_: A format that specifies the type of the package with the statuses to update.
            package: The name of the package with the version statuses to update.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version to be updated. The package component that specifies its
                namespace depends on its type. For example: The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/versions/update_status"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePackageVersionsStatusResult],
            error_mapper=update_package_versions_status2_error_mapper,
            request_options=request_options,
        )


class AsyncPackagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def copy_package_versions2(
        self,
        domain: str,
        source_repository: str,
        destination_repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CopyPackageVersionsResult, CopyPackageVersions2ErrorBody]:
        """Copies package versions from one repository to another repository in the same domain. You must specify
        versions or versionRevisions. You cannot specify both.

        Args:
            domain: The name of the domain that contains the source and destination repositories.
            source_repository: The name of the repository that contains the package versions to be copied.
            destination_repository: The name of the repository into which package versions are copied.
            format_: The format of the package versions to be copied.
            package: The name of the package that contains the versions to be copied.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be copied. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when copying package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/versions/copy"),
            query_params=[
                param[str]("domain", domain),
                param[str]("source-repository", source_repository),
                param[str]("destination-repository", destination_repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageVersionsCopyRequest | V1PackageVersionsCopyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CopyPackageVersionsResult],
            error_mapper=copy_package_versions2_error_mapper,
            request_options=request_options,
        )

    async def delete_package2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePackageResult, DeletePackage2ErrorBody]:
        """Deletes a package and all associated package versions. A deleted package cannot be restored. To delete one or
        more package versions, use the DeletePackageVersions API.

        Args:
            domain: The name of the domain that contains the package to delete.
            repository: The name of the repository that contains the package to delete.
            format_: The format of the requested package to delete.
            package: The name of the package to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package to delete. The package component that specifies its namespace
                depends on its type. For example: The namespace is required when deleting packages of the following
                formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of
                an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/package"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePackageResult],
            error_mapper=delete_package2_error_mapper,
            request_options=request_options,
        )

    async def delete_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePackageVersionsResult, DeletePackageVersions2ErrorBody]:
        """Deletes one or more versions of a package. A deleted package version cannot be restored in your repository.
        If you want to remove a package version from your repository and be able to restore it later, set its status to
        Archived. Archived packages cannot be downloaded from a repository and don't show up with list package APIs (for
        example, ListPackageVersions), but you can restore them using UpdatePackageVersionsStatus.

        Args:
            domain: The name of the domain that contains the package to delete.
            repository: The name of the repository that contains the package versions to delete.
            format_: The format of the package versions to delete.
            package: The name of the package with the versions to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be deleted. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when deleting package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/versions/delete"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageVersionsDeleteRequest | V1PackageVersionsDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePackageVersionsResult],
            error_mapper=delete_package_versions2_error_mapper,
            request_options=request_options,
        )

    async def describe_package2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribePackageResult, DescribePackage2ErrorBody]:
        """Returns a PackageDescription object that contains information about the requested package.

        Args:
            domain: The name of the domain that contains the repository that contains the package.
            repository: The name of the repository that contains the requested package.
            format_: A format that specifies the type of the requested package.
            package: The name of the requested package.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the requested package. The package component that specifies its namespace
                depends on its type. For example: The namespace is required when requesting packages of the following
                formats: Maven Swift generic The namespace of a Maven package version is its groupId. The namespace of
                an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePackageResult],
            error_mapper=describe_package2_error_mapper,
            request_options=request_options,
        )

    async def describe_package_version2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribePackageVersionResult, DescribePackageVersion2ErrorBody]:
        """Returns a PackageVersionDescription object that contains information about the requested package version.

        Args:
            domain: The name of the domain that contains the repository that contains the package version.
            repository: The name of the repository that contains the package version.
            format_: A format that specifies the type of the requested package version.
            package: The name of the requested package version.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the requested package version. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when requesting package versions
                of the following formats: Maven Swift generic The namespace of a Maven package version is its groupId.
                The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package/version"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePackageVersionResult],
            error_mapper=describe_package_version2_error_mapper,
            request_options=request_options,
        )

    async def dispose_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisposePackageVersionsResult, DisposePackageVersions2ErrorBody]:
        """Deletes the assets in package versions and sets the package versions' status to Disposed. A disposed package
        version cannot be restored in your repository because its assets are deleted. To view all disposed package
        versions in a repository, use ListPackageVersions and set the status parameter to Disposed. To view information
        about a disposed package version, use DescribePackageVersion.

        Args:
            domain: The name of the domain that contains the repository you want to dispose.
            repository: The name of the repository that contains the package versions you want to dispose.
            format_: A format that specifies the type of package versions you want to dispose.
            package: The name of the package with the versions you want to dispose.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package versions to be disposed. The package component that specifies its
                namespace depends on its type. For example: The namespace is required when disposing package versions of
                the following formats: Maven Swift generic The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/versions/dispose"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageVersionsDisposeRequest | V1PackageVersionsDisposeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisposePackageVersionsResult],
            error_mapper=dispose_package_versions2_error_mapper,
            request_options=request_options,
        )

    async def get_package_version_asset2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        asset: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPackageVersionAssetResult, GetPackageVersionAsset2ErrorBody]:
        """Returns an asset (or file) that is in a package. For example, for a Maven package version, use
        GetPackageVersionAsset to download a JAR file, a POM file, or any other assets in the package version.

        Args:
            domain: The name of the domain that contains the repository that contains the package version with the
                requested asset.
            repository: The repository that contains the package version with the requested asset.
            format_: A format that specifies the type of the package version with the requested asset file.
            package: The name of the package that contains the requested asset.
            version: A string that contains the package version (for example, 3.5.2).
            asset: The name of the requested asset.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested asset file. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when requesting
                assets from package versions of the following formats: Maven Swift generic The namespace of a Maven
                package version is its groupId. The namespace of an npm or Swift package version is its scope. The
                namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not
                contain a corresponding component, package versions of those formats do not have a namespace.
            revision: The name of the package version revision that contains the requested asset.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package/version/asset"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str]("asset", asset),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
                param[str | None]("revision", revision),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPackageVersionAssetResult],
            error_mapper=get_package_version_asset2_error_mapper,
            request_options=request_options,
        )

    async def get_package_version_readme2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPackageVersionReadmeResult, GetPackageVersionReadme2ErrorBody]:
        """Gets the readme file or descriptive text for a package version. The returned text might contain formatting.
        For example, it might contain formatting for Markdown or reStructuredText.

        Args:
            domain: The name of the domain that contains the repository that contains the package version with the
                requested readme file.
            repository: The repository that contains the package with the requested readme file.
            format_: A format that specifies the type of the package version with the requested readme file.
            package: The name of the package version that contains the requested readme file.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested readme file. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when requesting the
                readme from package versions of the following formats: Maven Swift generic The namespace of a Maven
                package version is its groupId. The namespace of an npm or Swift package version is its scope. The
                namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not
                contain a corresponding component, package versions of those formats do not have a namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package/version/readme"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPackageVersionReadmeResult],
            error_mapper=get_package_version_readme2_error_mapper,
            request_options=request_options,
        )

    async def list_package_version_assets2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageVersionAssetsResult, ListPackageVersionAssets2ErrorBody]:
        """Returns a list of AssetSummary objects for assets in a package version.

        Args:
            domain: The name of the domain that contains the repository associated with the package version assets.
            repository: The name of the repository that contains the package that contains the requested package version
                assets.
            format_: The format of the package that contains the requested package version assets.
            package: The name of the package that contains the requested package version assets.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version that contains the requested package version assets. The
                package component that specifies its namespace depends on its type. For example: The namespace is
                required requesting assets from package versions of the following formats: Maven Swift generic The
                namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is
                its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package
                versions do not contain a corresponding component, package versions of those formats do not have a nam
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/version/assets"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPackageVersionAssetsResult],
            error_mapper=list_package_version_assets2_error_mapper,
            request_options=request_options,
        )

    async def list_package_version_dependencies2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageVersionDependenciesResult, ListPackageVersionDependencies2ErrorBody]:
        """Returns the direct dependencies for a package version. The dependencies are returned as PackageDependency
        objects. CodeArtifact extracts the dependencies for a package version from the metadata file for the package
        format (for example, the package.json file for npm packages and the pom.xml file for Maven). Any package version
        dependencies that are not listed in the configuration file are not returned.

        Args:
            domain: The name of the domain that contains the repository that contains the requested package version
                dependencies.
            repository: The name of the repository that contains the requested package version.
            format_: The format of the package with the requested dependencies.
            package: The name of the package versions' package.
            version: A string that contains the package version (for example, 3.5.2).
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version with the requested dependencies. The package component that
                specifies its namespace depends on its type. For example: The namespace is required when listing
                dependencies from package versions of the following formats: Maven The namespace of a Maven package
                version is its groupId. The namespace of an npm package version is its scope. Python and NuGet package
                versions do not contain a corresponding component, package versions of those formats do not have a
                namespace.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/version/dependencies"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
                param[str | None]("next-token", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPackageVersionDependenciesResult],
            error_mapper=list_package_version_dependencies2_error_mapper,
            request_options=request_options,
        )

    async def list_package_versions2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        status: StatusListPackageVersionsOrStr | None = None,
        sort_by: SortByOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        origin_type: OriginTypeListPackageVersionsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageVersionsResult, ListPackageVersions2ErrorBody]:
        """Returns a list of PackageVersionSummary objects for package versions in a repository that match the request
        parameters. Package versions of all statuses will be returned by default when calling list-package-versions with
        no --status parameter.

        Args:
            domain: The name of the domain that contains the repository that contains the requested package versions.
            repository: The name of the repository that contains the requested package versions.
            format_: The format of the package versions you want to list.
            package: The name of the package for which you want to request package versions.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package that contains the requested package versions. The package component
                that specifies its namespace depends on its type. For example: The namespace is required when deleting
                package versions of the following formats: Maven Swift generic The namespace of a Maven package version
                is its groupId. The namespace of an npm or Swift package version is its scope. The namespace of a
                generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a
                corresponding component, package versions of those formats do not have a namespace.
            status: A string that filters the requested package versions by status.
            sort_by: How to sort the requested list of package versions.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            origin_type: The originType used to filter package versions. Only package versions with the provided
                originType will be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/versions"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
                param[StatusListPackageVersionsOrStr | None]("status", status),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
                param[OriginTypeListPackageVersionsOrStr | None]("originType", origin_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPackageVersionsResult],
            error_mapper=list_package_versions2_error_mapper,
            request_options=request_options,
        )

    async def list_packages(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        format_: FormatVariantKdcpcjOrStr | None = None,
        namespace: str | None = None,
        package_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        publish: PublishListPackagesOrStr | None = None,
        upstream: UpstreamListPackagesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackagesResult, ListPackagesErrorBody]:
        """Returns a list of PackageSummary objects for packages in a repository that match the request parameters.

        Args:
            domain: The name of the domain that contains the repository that contains the requested packages.
            repository: The name of the repository that contains the requested packages.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            format_: The format used to filter requested packages. Only packages from the provided format will be
                returned.
            namespace: The namespace prefix used to filter requested packages. Only packages with a namespace that
                starts with the provided string value are returned. Note that although this option is called --namespace
                and not --namespace-prefix, it has prefix-matching behavior. Each package format uses namespace as
                follows: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift
                package version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby,
                and Cargo package versions do not contain a corresponding component, package versions of those format
            package_prefix: A prefix used to filter requested packages. Only packages with names that start with
                packagePrefix are returned.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            publish: The value of the Publish package origin control restriction used to filter requested packages. Only
                packages with the provided restriction are returned. For more information, see
                PackageOriginRestrictions.
            upstream: The value of the Upstream package origin control restriction used to filter requested packages.
                Only packages with the provided restriction are returned. For more information, see
                PackageOriginRestrictions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/packages"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
                param[FormatVariantKdcpcjOrStr | None]("format", format_),
                param[str | None]("namespace", namespace),
                param[str | None]("package-prefix", package_prefix),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
                param[PublishListPackagesOrStr | None]("publish", publish),
                param[UpstreamListPackagesOrStr | None]("upstream", upstream),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPackagesResult],
            error_mapper=list_packages_error_mapper,
            request_options=request_options,
        )

    async def publish_package_version2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        version: str,
        asset: str,
        x_amz_content_sha256: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        unfinished: bool | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PublishPackageVersionResult, PublishPackageVersion2ErrorBody]:
        """Creates a new package version containing one or more assets (or files). The unfinished flag can be used to
        keep the package version in the Unfinished state until all of its assets have been uploaded (see Package version
        status in the CodeArtifact user guide). To set the package version’s status to Published, omit the unfinished
        flag when uploading the final asset, or set the status using UpdatePackageVersionStatus. Once a package
        version’s status is set to Published, it cannot change back to Unfinished. Only generic packages can be
        published using this API. For more information, see Using generic packages in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain that contains the repository that contains the package version to publish.
            repository: The name of the repository that the package version will be published to.
            format_: A format that specifies the type of the package version with the requested asset file. The only
                supported value is generic.
            package: The name of the package version to publish.
            version: The package version to publish (for example, 3.5.2).
            asset: The name of the asset to publish. Asset names can include Unicode letters and numbers, and the
                following special characters: ~ ! @ ^ & ( ) - `` _ + [ ] { } ; , . ``
            x_amz_content_sha256: The SHA256 hash of the assetContent to publish. This value must be calculated by the
                caller and provided with the request (see Publishing a generic package in the CodeArtifact User Guide).
                This value is used as an integrity check to verify that the assetContent has not changed after it was
                originally sent.
            domain_owner: The 12-digit account number of the AWS account that owns the domain. It does not include
                dashes or spaces.
            namespace: The namespace of the package version to publish.
            unfinished: Specifies whether the package version should remain in the unfinished state. If omitted, the
                package version status will be set to Published (see Package version status in the CodeArtifact User
                Guide). Valid values: unfinished
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/version/publish"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str]("version", version),
                param[str]("asset", asset),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
                param[bool | None]("unfinished", unfinished),
            ],
            headers=[param[str]("x-amz-content-sha256", x_amz_content_sha256), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PublishPackageVersionResult],
            error_mapper=publish_package_version2_error_mapper,
            request_options=request_options,
        )

    async def put_package_origin_configuration2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageRequest | V1PackageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutPackageOriginConfigurationResult, PutPackageOriginConfiguration2ErrorBody]:
        """Sets the package origin configuration for a package. The package origin configuration determines how new
        versions of a package can be added to a repository. You can allow or block direct publishing of new package
        versions, or ingestion and retaining of new package versions from an external connection or upstream source. For
        more information about package origin controls and configuration, see Editing package origin controls in the
        CodeArtifact User Guide. PutPackageOriginConfiguration can be called on a package that doesn't yet exist in the
        repository. When called on a package that does not exist, a package is created in the repository with no
        versions and the requested restrictions are set on the package. This can be used to preemptively block ingesting
        or retaining any versions from external connections or upstream repositories, or to block publishing any
        versions of the package into the repository before connecting any package managers or publishers to the
        repository.

        Args:
            domain: The name of the domain that contains the repository that contains the package.
            repository: The name of the repository that contains the package.
            format_: A format that specifies the type of the package to be updated.
            package: The name of the package to be updated.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package to be updated. The package component that specifies its namespace
                depends on its type. For example: The namespace of a Maven package version is its groupId. The namespace
                of an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
                Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
                versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageRequest | V1PackageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutPackageOriginConfigurationResult],
            error_mapper=put_package_origin_configuration2_error_mapper,
            request_options=request_options,
        )

    async def update_package_versions_status2(
        self,
        domain: str,
        repository: str,
        format_: FormatVariantKdcpcjOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        body: V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageVersionsStatusResult, UpdatePackageVersionsStatus2ErrorBody]:
        """Updates the status of one or more versions of a package. Using UpdatePackageVersionsStatus, you can update
        the status of package versions to Archived, Published, or Unlisted. To set the status of a package version to
        Disposed, use DisposePackageVersions.

        Args:
            domain: The name of the domain that contains the repository that contains the package versions with a status
                to be updated.
            repository: The repository that contains the package versions with the status you want to update.
            format_: A format that specifies the type of the package with the statuses to update.
            package: The name of the package with the version statuses to update.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package version to be updated. The package component that specifies its
                namespace depends on its type. For example: The namespace of a Maven package version is its groupId. The
                namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
                namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component,
                package versions of those formats do not have a namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package/versions/update_status"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatVariantKdcpcjOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageVersionsUpdateStatusRequest | V1PackageVersionsUpdateStatusRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePackageVersionsStatusResult],
            error_mapper=update_package_versions_status2_error_mapper,
            request_options=request_options,
        )
