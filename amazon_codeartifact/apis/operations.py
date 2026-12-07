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
from ..errors.get_associated_package_group_error import (
    GetAssociatedPackageGroupErrorBody,
    get_associated_package_group_error_mapper,
)
from ..errors.list_allowed_repositories_for_group_error import (
    ListAllowedRepositoriesForGroupErrorBody,
    list_allowed_repositories_for_group_error_mapper,
)
from ..errors.list_associated_packages_error import (
    ListAssociatedPackagesErrorBody,
    list_associated_packages_error_mapper,
)
from ..errors.list_package_groups_error import ListPackageGroupsErrorBody, list_package_groups_error_mapper
from ..errors.list_sub_package_groups_error import ListSubPackageGroupsErrorBody, list_sub_package_groups_error_mapper
from ..errors.update_package_group_origin_configuration_error import (
    UpdatePackageGroupOriginConfigurationErrorBody,
    update_package_group_origin_configuration_error_mapper,
)
from ..models.enums.format_get_associated_package_group import FormatGetAssociatedPackageGroupOrStr
from ..models.enums.origin_restriction_type_list_allowed_repositories_for_group import (
    OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr,
)
from ..models.get_associated_package_group_result import GetAssociatedPackageGroupResult
from ..models.list_allowed_repositories_for_group_result import ListAllowedRepositoriesForGroupResult
from ..models.list_associated_packages_result import ListAssociatedPackagesResult
from ..models.list_package_groups_result import ListPackageGroupsResult
from ..models.list_sub_package_groups_result import ListSubPackageGroupsResult
from ..models.update_package_group_origin_configuration_result import UpdatePackageGroupOriginConfigurationResult
from ..models.v1_package_group_origin_configuration_request import (
    V1PackageGroupOriginConfigurationRequest,
    V1PackageGroupOriginConfigurationRequestDict,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def get_associated_package_group(
        self,
        domain: str,
        format_: FormatGetAssociatedPackageGroupOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAssociatedPackageGroupResult:
        """Returns the most closely associated package group to the specified package. This API does not require that
        the package exist in any repository in the domain. As such, GetAssociatedPackageGroup can be used to see which
        package group's origin configuration applies to a package before that package is in a repository. This can be
        helpful to check if public packages are blocked without ingesting them. For information package group
        association and matching, see Package group definition syntax and matching behavior in the CodeArtifact User
        Guide.

        Args:
            domain: The name of the domain that contains the package from which to get the associated package group.
            format_: The format of the package from which to get the associated package group.
            package: The package from which to get the associated package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package from which to get the associated package group. The package
                component that specifies its namespace depends on its type. For example: The namespace is required when
                getting associated package groups from packages of the following formats: Maven Swift generic The
                namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is
                its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package
                versions do not contain a corresponding component, package versions of those formats do not have a na
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_associated_package_group(
                domain,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                request_options=request_options,
            ),
        )

    def list_allowed_repositories_for_group(
        self,
        domain: str,
        package_group: str,
        origin_restriction_type: OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAllowedRepositoriesForGroupResult:
        """Lists the repositories in the added repositories list of the specified restriction type for a package group.
        For more information about restriction types and added repository lists, see Package group origin controls in
        the CodeArtifact User Guide.

        Args:
            domain: The name of the domain that contains the package group from which to list allowed repositories.
            package_group: The pattern of the package group from which to list allowed repositories.
            origin_restriction_type: The origin configuration restriction type of which to list allowed repositories.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_allowed_repositories_for_group(
                domain,
                package_group,
                origin_restriction_type,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_associated_packages(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        preview: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssociatedPackagesResult:
        """Returns a list of packages associated with the requested package group. For information package group
        association and matching, see Package group definition syntax and matching behavior in the CodeArtifact User
        Guide.

        Args:
            domain: The name of the domain that contains the package group from which to list associated packages.
            package_group: The pattern of the package group from which to list associated packages.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            preview: When this flag is included, ListAssociatedPackages will return a list of packages that would be
                associated with a package group, even if it does not exist.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_associated_packages(
                domain,
                package_group,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                preview=preview,
                request_options=request_options,
            ),
        )

    def list_package_groups(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        prefix: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPackageGroupsResult:
        """Returns a list of package groups in the requested domain.

        Args:
            domain: The domain for which you want to list package groups.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            prefix: A prefix for which to search package groups. When included, ListPackageGroups will return only
                package groups with patterns that match the prefix.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_package_groups(
                domain,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                prefix=prefix,
                request_options=request_options,
            ),
        )

    def list_sub_package_groups(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSubPackageGroupsResult:
        """Returns a list of direct children of the specified package group. For information package group hierarchy,
        see Package group definition syntax and matching behavior in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain which contains the package group from which to list sub package groups.
            package_group: The pattern of the package group from which to list sub package groups.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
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
            self._with_raw_response.list_sub_package_groups(
                domain,
                package_group,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_package_group_origin_configuration(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupOriginConfigurationRequest | V1PackageGroupOriginConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePackageGroupOriginConfigurationResult:
        """Updates the package origin configuration for a package group. The package origin configuration determines how
        new versions of a package can be added to a repository. You can allow or block direct publishing of new package
        versions, or ingestion and retaining of new package versions from an external connection or upstream source. For
        more information about package group origin controls and configuration, see Package group origin controls in the
        CodeArtifact User Guide.

        Args:
            domain: The name of the domain which contains the package group for which to update the origin
                configuration.
            package_group: The pattern of the package group for which to update the origin configuration.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_package_group_origin_configuration(
                domain, package_group, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def get_associated_package_group(
        self,
        domain: str,
        format_: FormatGetAssociatedPackageGroupOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAssociatedPackageGroupResult:
        """Returns the most closely associated package group to the specified package. This API does not require that
        the package exist in any repository in the domain. As such, GetAssociatedPackageGroup can be used to see which
        package group's origin configuration applies to a package before that package is in a repository. This can be
        helpful to check if public packages are blocked without ingesting them. For information package group
        association and matching, see Package group definition syntax and matching behavior in the CodeArtifact User
        Guide.

        Args:
            domain: The name of the domain that contains the package from which to get the associated package group.
            format_: The format of the package from which to get the associated package group.
            package: The package from which to get the associated package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package from which to get the associated package group. The package
                component that specifies its namespace depends on its type. For example: The namespace is required when
                getting associated package groups from packages of the following formats: Maven Swift generic The
                namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is
                its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package
                versions do not contain a corresponding component, package versions of those formats do not have a na
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_associated_package_group(
                domain,
                format_,
                package,
                domain_owner=domain_owner,
                namespace=namespace,
                request_options=request_options,
            ),
        )

    async def list_allowed_repositories_for_group(
        self,
        domain: str,
        package_group: str,
        origin_restriction_type: OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAllowedRepositoriesForGroupResult:
        """Lists the repositories in the added repositories list of the specified restriction type for a package group.
        For more information about restriction types and added repository lists, see Package group origin controls in
        the CodeArtifact User Guide.

        Args:
            domain: The name of the domain that contains the package group from which to list allowed repositories.
            package_group: The pattern of the package group from which to list allowed repositories.
            origin_restriction_type: The origin configuration restriction type of which to list allowed repositories.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_allowed_repositories_for_group(
                domain,
                package_group,
                origin_restriction_type,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_associated_packages(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        preview: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssociatedPackagesResult:
        """Returns a list of packages associated with the requested package group. For information package group
        association and matching, see Package group definition syntax and matching behavior in the CodeArtifact User
        Guide.

        Args:
            domain: The name of the domain that contains the package group from which to list associated packages.
            package_group: The pattern of the package group from which to list associated packages.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            preview: When this flag is included, ListAssociatedPackages will return a list of packages that would be
                associated with a package group, even if it does not exist.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_associated_packages(
                domain,
                package_group,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                preview=preview,
                request_options=request_options,
            ),
        )

    async def list_package_groups(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        prefix: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPackageGroupsResult:
        """Returns a list of package groups in the requested domain.

        Args:
            domain: The domain for which you want to list package groups.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            prefix: A prefix for which to search package groups. When included, ListPackageGroups will return only
                package groups with patterns that match the prefix.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_package_groups(
                domain,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                prefix=prefix,
                request_options=request_options,
            ),
        )

    async def list_sub_package_groups(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSubPackageGroupsResult:
        """Returns a list of direct children of the specified package group. For information package group hierarchy,
        see Package group definition syntax and matching behavior in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain which contains the package group from which to list sub package groups.
            package_group: The pattern of the package group from which to list sub package groups.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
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
            await self._with_raw_response.list_sub_package_groups(
                domain,
                package_group,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_package_group_origin_configuration(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupOriginConfigurationRequest | V1PackageGroupOriginConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePackageGroupOriginConfigurationResult:
        """Updates the package origin configuration for a package group. The package origin configuration determines how
        new versions of a package can be added to a repository. You can allow or block direct publishing of new package
        versions, or ingestion and retaining of new package versions from an external connection or upstream source. For
        more information about package group origin controls and configuration, see Package group origin controls in the
        CodeArtifact User Guide.

        Args:
            domain: The name of the domain which contains the package group for which to update the origin
                configuration.
            package_group: The pattern of the package group for which to update the origin configuration.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_package_group_origin_configuration(
                domain, package_group, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_associated_package_group(
        self,
        domain: str,
        format_: FormatGetAssociatedPackageGroupOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAssociatedPackageGroupResult, GetAssociatedPackageGroupErrorBody]:
        """Returns the most closely associated package group to the specified package. This API does not require that
        the package exist in any repository in the domain. As such, GetAssociatedPackageGroup can be used to see which
        package group's origin configuration applies to a package before that package is in a repository. This can be
        helpful to check if public packages are blocked without ingesting them. For information package group
        association and matching, see Package group definition syntax and matching behavior in the CodeArtifact User
        Guide.

        Args:
            domain: The name of the domain that contains the package from which to get the associated package group.
            format_: The format of the package from which to get the associated package group.
            package: The package from which to get the associated package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package from which to get the associated package group. The package
                component that specifies its namespace depends on its type. For example: The namespace is required when
                getting associated package groups from packages of the following formats: Maven Swift generic The
                namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is
                its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package
                versions do not contain a corresponding component, package versions of those formats do not have a na
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/get-associated-package-group"),
            query_params=[
                param[str]("domain", domain),
                param[FormatGetAssociatedPackageGroupOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAssociatedPackageGroupResult],
            error_mapper=get_associated_package_group_error_mapper,
            request_options=request_options,
        )

    def list_allowed_repositories_for_group(
        self,
        domain: str,
        package_group: str,
        origin_restriction_type: OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAllowedRepositoriesForGroupResult, ListAllowedRepositoriesForGroupErrorBody]:
        """Lists the repositories in the added repositories list of the specified restriction type for a package group.
        For more information about restriction types and added repository lists, see Package group origin controls in
        the CodeArtifact User Guide.

        Args:
            domain: The name of the domain that contains the package group from which to list allowed repositories.
            package_group: The pattern of the package group from which to list allowed repositories.
            origin_restriction_type: The origin configuration restriction type of which to list allowed repositories.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package-group-allowed-repositories"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr](
                    "originRestrictionType", origin_restriction_type
                ),
                param[str | None]("domain-owner", domain_owner),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAllowedRepositoriesForGroupResult],
            error_mapper=list_allowed_repositories_for_group_error_mapper,
            request_options=request_options,
        )

    def list_associated_packages(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        preview: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssociatedPackagesResult, ListAssociatedPackagesErrorBody]:
        """Returns a list of packages associated with the requested package group. For information package group
        association and matching, see Package group definition syntax and matching behavior in the CodeArtifact User
        Guide.

        Args:
            domain: The name of the domain that contains the package group from which to list associated packages.
            package_group: The pattern of the package group from which to list associated packages.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            preview: When this flag is included, ListAssociatedPackages will return a list of packages that would be
                associated with a package group, even if it does not exist.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/list-associated-packages"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[str | None]("domain-owner", domain_owner),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
                param[bool | None]("preview", preview),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssociatedPackagesResult],
            error_mapper=list_associated_packages_error_mapper,
            request_options=request_options,
        )

    def list_package_groups(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        prefix: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageGroupsResult, ListPackageGroupsErrorBody]:
        """Returns a list of package groups in the requested domain.

        Args:
            domain: The domain for which you want to list package groups.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            prefix: A prefix for which to search package groups. When included, ListPackageGroups will return only
                package groups with patterns that match the prefix.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package-groups"),
            query_params=[
                param[str]("domain", domain),
                param[str | None]("domain-owner", domain_owner),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
                param[str | None]("prefix", prefix),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPackageGroupsResult],
            error_mapper=list_package_groups_error_mapper,
            request_options=request_options,
        )

    def list_sub_package_groups(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubPackageGroupsResult, ListSubPackageGroupsErrorBody]:
        """Returns a list of direct children of the specified package group. For information package group hierarchy,
        see Package group definition syntax and matching behavior in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain which contains the package group from which to list sub package groups.
            package_group: The pattern of the package group from which to list sub package groups.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package-groups/sub-groups"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[str | None]("domain-owner", domain_owner),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSubPackageGroupsResult],
            error_mapper=list_sub_package_groups_error_mapper,
            request_options=request_options,
        )

    def update_package_group_origin_configuration(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupOriginConfigurationRequest | V1PackageGroupOriginConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageGroupOriginConfigurationResult, UpdatePackageGroupOriginConfigurationErrorBody]:
        """Updates the package origin configuration for a package group. The package origin configuration determines how
        new versions of a package can be added to a repository. You can allow or block direct publishing of new package
        versions, or ingestion and retaining of new package versions from an external connection or upstream source. For
        more information about package group origin controls and configuration, see Package group origin controls in the
        CodeArtifact User Guide.

        Args:
            domain: The name of the domain which contains the package group for which to update the origin
                configuration.
            package_group: The pattern of the package group for which to update the origin configuration.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/package-group-origin-configuration"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1PackageGroupOriginConfigurationRequest | V1PackageGroupOriginConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePackageGroupOriginConfigurationResult],
            error_mapper=update_package_group_origin_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_associated_package_group(
        self,
        domain: str,
        format_: FormatGetAssociatedPackageGroupOrStr,
        package: str,
        *,
        domain_owner: str | None = None,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAssociatedPackageGroupResult, GetAssociatedPackageGroupErrorBody]:
        """Returns the most closely associated package group to the specified package. This API does not require that
        the package exist in any repository in the domain. As such, GetAssociatedPackageGroup can be used to see which
        package group's origin configuration applies to a package before that package is in a repository. This can be
        helpful to check if public packages are blocked without ingesting them. For information package group
        association and matching, see Package group definition syntax and matching behavior in the CodeArtifact User
        Guide.

        Args:
            domain: The name of the domain that contains the package from which to get the associated package group.
            format_: The format of the package from which to get the associated package group.
            package: The package from which to get the associated package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            namespace: The namespace of the package from which to get the associated package group. The package
                component that specifies its namespace depends on its type. For example: The namespace is required when
                getting associated package groups from packages of the following formats: Maven Swift generic The
                namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version is
                its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package
                versions do not contain a corresponding component, package versions of those formats do not have a na
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/get-associated-package-group"),
            query_params=[
                param[str]("domain", domain),
                param[FormatGetAssociatedPackageGroupOrStr]("format", format_),
                param[str]("package", package),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("namespace", namespace),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAssociatedPackageGroupResult],
            error_mapper=get_associated_package_group_error_mapper,
            request_options=request_options,
        )

    async def list_allowed_repositories_for_group(
        self,
        domain: str,
        package_group: str,
        origin_restriction_type: OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAllowedRepositoriesForGroupResult, ListAllowedRepositoriesForGroupErrorBody]:
        """Lists the repositories in the added repositories list of the specified restriction type for a package group.
        For more information about restriction types and added repository lists, see Package group origin controls in
        the CodeArtifact User Guide.

        Args:
            domain: The name of the domain that contains the package group from which to list allowed repositories.
            package_group: The pattern of the package group from which to list allowed repositories.
            origin_restriction_type: The origin configuration restriction type of which to list allowed repositories.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package-group-allowed-repositories"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr](
                    "originRestrictionType", origin_restriction_type
                ),
                param[str | None]("domain-owner", domain_owner),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAllowedRepositoriesForGroupResult],
            error_mapper=list_allowed_repositories_for_group_error_mapper,
            request_options=request_options,
        )

    async def list_associated_packages(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        preview: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssociatedPackagesResult, ListAssociatedPackagesErrorBody]:
        """Returns a list of packages associated with the requested package group. For information package group
        association and matching, see Package group definition syntax and matching behavior in the CodeArtifact User
        Guide.

        Args:
            domain: The name of the domain that contains the package group from which to list associated packages.
            package_group: The pattern of the package group from which to list associated packages.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            preview: When this flag is included, ListAssociatedPackages will return a list of packages that would be
                associated with a package group, even if it does not exist.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/list-associated-packages"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[str | None]("domain-owner", domain_owner),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
                param[bool | None]("preview", preview),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssociatedPackagesResult],
            error_mapper=list_associated_packages_error_mapper,
            request_options=request_options,
        )

    async def list_package_groups(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        prefix: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageGroupsResult, ListPackageGroupsErrorBody]:
        """Returns a list of package groups in the requested domain.

        Args:
            domain: The domain for which you want to list package groups.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            prefix: A prefix for which to search package groups. When included, ListPackageGroups will return only
                package groups with patterns that match the prefix.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package-groups"),
            query_params=[
                param[str]("domain", domain),
                param[str | None]("domain-owner", domain_owner),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
                param[str | None]("prefix", prefix),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPackageGroupsResult],
            error_mapper=list_package_groups_error_mapper,
            request_options=request_options,
        )

    async def list_sub_package_groups(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubPackageGroupsResult, ListSubPackageGroupsErrorBody]:
        """Returns a list of direct children of the specified package group. For information package group hierarchy,
        see Package group definition syntax and matching behavior in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain which contains the package group from which to list sub package groups.
            package_group: The pattern of the package group from which to list sub package groups.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package-groups/sub-groups"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[str | None]("domain-owner", domain_owner),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSubPackageGroupsResult],
            error_mapper=list_sub_package_groups_error_mapper,
            request_options=request_options,
        )

    async def update_package_group_origin_configuration(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupOriginConfigurationRequest | V1PackageGroupOriginConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageGroupOriginConfigurationResult, UpdatePackageGroupOriginConfigurationErrorBody]:
        """Updates the package origin configuration for a package group. The package origin configuration determines how
        new versions of a package can be added to a repository. You can allow or block direct publishing of new package
        versions, or ingestion and retaining of new package versions from an external connection or upstream source. For
        more information about package group origin controls and configuration, see Package group origin controls in the
        CodeArtifact User Guide.

        Args:
            domain: The name of the domain which contains the package group for which to update the origin
                configuration.
            package_group: The pattern of the package group for which to update the origin configuration.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/package-group-origin-configuration"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1PackageGroupOriginConfigurationRequest | V1PackageGroupOriginConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePackageGroupOriginConfigurationResult],
            error_mapper=update_package_group_origin_configuration_error_mapper,
            request_options=request_options,
        )
