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
from ..errors.create_package_group_error import CreatePackageGroupErrorBody, create_package_group_error_mapper
from ..errors.delete_package_group_error import DeletePackageGroupErrorBody, delete_package_group_error_mapper
from ..errors.describe_package_group_error import DescribePackageGroupErrorBody, describe_package_group_error_mapper
from ..errors.list_package_groups2_error import ListPackageGroups2ErrorBody, list_package_groups2_error_mapper
from ..errors.list_sub_package_groups2_error import (
    ListSubPackageGroups2ErrorBody,
    list_sub_package_groups2_error_mapper,
)
from ..errors.update_package_group_error import UpdatePackageGroupErrorBody, update_package_group_error_mapper
from ..models.create_package_group_result import CreatePackageGroupResult
from ..models.delete_package_group_result import DeletePackageGroupResult
from ..models.describe_package_group_result import DescribePackageGroupResult
from ..models.list_package_groups_result import ListPackageGroupsResult
from ..models.list_sub_package_groups_result import ListSubPackageGroupsResult
from ..models.update_package_group_result import UpdatePackageGroupResult
from ..models.v1_package_group_request import V1PackageGroupRequest, V1PackageGroupRequestDict
from ..models.v1_package_group_request_update_package_group import (
    V1PackageGroupRequestUpdatePackageGroup,
    V1PackageGroupRequestUpdatePackageGroupDict,
)
from ..server.server import Server


class PackageGroup:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PackageGroupWithRawResponse(client, server, auth)

    def create_package_group(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupRequest | V1PackageGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePackageGroupResult:
        """Creates a package group. For more information about creating package groups, including example CLI commands,
        see Create a package group in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain in which you want to create a package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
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
            self._with_raw_response.create_package_group(
                domain, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    def delete_package_group(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeletePackageGroupResult:
        """Deletes a package group. Deleting a package group does not delete packages or package versions associated
        with the package group. When a package group is deleted, the direct child package groups will become children of
        the package group's direct parent package group. Therefore, if any of the child groups are inheriting any
        settings from the parent, those settings could change.

        Args:
            domain: The domain that contains the package group to be deleted.
            package_group: The pattern of the package group to be deleted.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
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
            self._with_raw_response.delete_package_group(
                domain, package_group, domain_owner=domain_owner, request_options=request_options
            ),
        )

    def describe_package_group(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribePackageGroupResult:
        """Returns a PackageGroupDescription object that contains information about the requested package group.

        Args:
            domain: The name of the domain that contains the package group.
            package_group: The pattern of the requested package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_package_group(
                domain, package_group, domain_owner=domain_owner, request_options=request_options
            ),
        )

    def list_package_groups2(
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
            self._with_raw_response.list_package_groups2(
                domain,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                prefix=prefix,
                request_options=request_options,
            ),
        )

    def list_sub_package_groups2(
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
            self._with_raw_response.list_sub_package_groups2(
                domain,
                package_group,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_package_group(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupRequestUpdatePackageGroup | V1PackageGroupRequestUpdatePackageGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePackageGroupResult:
        """Updates a package group. This API cannot be used to update a package group's origin configuration or pattern.
        To update a package group's origin configuration, use UpdatePackageGroupOriginConfiguration.

        Args:
            domain: The name of the domain which contains the package group to be updated.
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
            self._with_raw_response.update_package_group(
                domain, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PackageGroupWithRawResponse:
        return self._with_raw_response


class AsyncPackageGroup:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPackageGroupWithRawResponse(client, server, auth)

    async def create_package_group(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupRequest | V1PackageGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePackageGroupResult:
        """Creates a package group. For more information about creating package groups, including example CLI commands,
        see Create a package group in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain in which you want to create a package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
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
            await self._with_raw_response.create_package_group(
                domain, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    async def delete_package_group(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeletePackageGroupResult:
        """Deletes a package group. Deleting a package group does not delete packages or package versions associated
        with the package group. When a package group is deleted, the direct child package groups will become children of
        the package group's direct parent package group. Therefore, if any of the child groups are inheriting any
        settings from the parent, those settings could change.

        Args:
            domain: The domain that contains the package group to be deleted.
            package_group: The pattern of the package group to be deleted.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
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
            await self._with_raw_response.delete_package_group(
                domain, package_group, domain_owner=domain_owner, request_options=request_options
            ),
        )

    async def describe_package_group(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribePackageGroupResult:
        """Returns a PackageGroupDescription object that contains information about the requested package group.

        Args:
            domain: The name of the domain that contains the package group.
            package_group: The pattern of the requested package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_package_group(
                domain, package_group, domain_owner=domain_owner, request_options=request_options
            ),
        )

    async def list_package_groups2(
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
            await self._with_raw_response.list_package_groups2(
                domain,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                prefix=prefix,
                request_options=request_options,
            ),
        )

    async def list_sub_package_groups2(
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
            await self._with_raw_response.list_sub_package_groups2(
                domain,
                package_group,
                domain_owner=domain_owner,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_package_group(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupRequestUpdatePackageGroup | V1PackageGroupRequestUpdatePackageGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePackageGroupResult:
        """Updates a package group. This API cannot be used to update a package group's origin configuration or pattern.
        To update a package group's origin configuration, use UpdatePackageGroupOriginConfiguration.

        Args:
            domain: The name of the domain which contains the package group to be updated.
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
            await self._with_raw_response.update_package_group(
                domain, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPackageGroupWithRawResponse:
        return self._with_raw_response


class PackageGroupWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_package_group(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupRequest | V1PackageGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePackageGroupResult, CreatePackageGroupErrorBody]:
        """Creates a package group. For more information about creating package groups, including example CLI commands,
        see Create a package group in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain in which you want to create a package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package-group"),
            query_params=[param[str]("domain", domain), param[str | None]("domain-owner", domain_owner)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageGroupRequest | V1PackageGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePackageGroupResult],
            error_mapper=create_package_group_error_mapper,
            request_options=request_options,
        )

    def delete_package_group(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePackageGroupResult, DeletePackageGroupErrorBody]:
        """Deletes a package group. Deleting a package group does not delete packages or package versions associated
        with the package group. When a package group is deleted, the direct child package groups will become children of
        the package group's direct parent package group. Therefore, if any of the child groups are inheriting any
        settings from the parent, those settings could change.

        Args:
            domain: The domain that contains the package group to be deleted.
            package_group: The pattern of the package group to be deleted.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/package-group"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePackageGroupResult],
            error_mapper=delete_package_group_error_mapper,
            request_options=request_options,
        )

    def describe_package_group(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribePackageGroupResult, DescribePackageGroupErrorBody]:
        """Returns a PackageGroupDescription object that contains information about the requested package group.

        Args:
            domain: The name of the domain that contains the package group.
            package_group: The pattern of the requested package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package-group"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[str | None]("domain-owner", domain_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePackageGroupResult],
            error_mapper=describe_package_group_error_mapper,
            request_options=request_options,
        )

    def list_package_groups2(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        prefix: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageGroupsResult, ListPackageGroups2ErrorBody]:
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
            error_mapper=list_package_groups2_error_mapper,
            request_options=request_options,
        )

    def list_sub_package_groups2(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubPackageGroupsResult, ListSubPackageGroups2ErrorBody]:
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
            error_mapper=list_sub_package_groups2_error_mapper,
            request_options=request_options,
        )

    def update_package_group(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupRequestUpdatePackageGroup | V1PackageGroupRequestUpdatePackageGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageGroupResult, UpdatePackageGroupErrorBody]:
        """Updates a package group. This API cannot be used to update a package group's origin configuration or pattern.
        To update a package group's origin configuration, use UpdatePackageGroupOriginConfiguration.

        Args:
            domain: The name of the domain which contains the package group to be updated.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/package-group"),
            query_params=[param[str]("domain", domain), param[str | None]("domain-owner", domain_owner)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1PackageGroupRequestUpdatePackageGroup | V1PackageGroupRequestUpdatePackageGroupDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePackageGroupResult],
            error_mapper=update_package_group_error_mapper,
            request_options=request_options,
        )


class AsyncPackageGroupWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_package_group(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupRequest | V1PackageGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePackageGroupResult, CreatePackageGroupErrorBody]:
        """Creates a package group. For more information about creating package groups, including example CLI commands,
        see Create a package group in the CodeArtifact User Guide.

        Args:
            domain: The name of the domain in which you want to create a package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/package-group"),
            query_params=[param[str]("domain", domain), param[str | None]("domain-owner", domain_owner)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PackageGroupRequest | V1PackageGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePackageGroupResult],
            error_mapper=create_package_group_error_mapper,
            request_options=request_options,
        )

    async def delete_package_group(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePackageGroupResult, DeletePackageGroupErrorBody]:
        """Deletes a package group. Deleting a package group does not delete packages or package versions associated
        with the package group. When a package group is deleted, the direct child package groups will become children of
        the package group's direct parent package group. Therefore, if any of the child groups are inheriting any
        settings from the parent, those settings could change.

        Args:
            domain: The domain that contains the package group to be deleted.
            package_group: The pattern of the package group to be deleted.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/package-group"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePackageGroupResult],
            error_mapper=delete_package_group_error_mapper,
            request_options=request_options,
        )

    async def describe_package_group(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribePackageGroupResult, DescribePackageGroupErrorBody]:
        """Returns a PackageGroupDescription object that contains information about the requested package group.

        Args:
            domain: The name of the domain that contains the package group.
            package_group: The pattern of the requested package group.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/package-group"),
            query_params=[
                param[str]("domain", domain),
                param[str]("package-group", package_group),
                param[str | None]("domain-owner", domain_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePackageGroupResult],
            error_mapper=describe_package_group_error_mapper,
            request_options=request_options,
        )

    async def list_package_groups2(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        prefix: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageGroupsResult, ListPackageGroups2ErrorBody]:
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
            error_mapper=list_package_groups2_error_mapper,
            request_options=request_options,
        )

    async def list_sub_package_groups2(
        self,
        domain: str,
        package_group: str,
        *,
        domain_owner: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubPackageGroupsResult, ListSubPackageGroups2ErrorBody]:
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
            error_mapper=list_sub_package_groups2_error_mapper,
            request_options=request_options,
        )

    async def update_package_group(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        body: V1PackageGroupRequestUpdatePackageGroup | V1PackageGroupRequestUpdatePackageGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageGroupResult, UpdatePackageGroupErrorBody]:
        """Updates a package group. This API cannot be used to update a package group's origin configuration or pattern.
        To update a package group's origin configuration, use UpdatePackageGroupOriginConfiguration.

        Args:
            domain: The name of the domain which contains the package group to be updated.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/package-group"),
            query_params=[param[str]("domain", domain), param[str | None]("domain-owner", domain_owner)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1PackageGroupRequestUpdatePackageGroup | V1PackageGroupRequestUpdatePackageGroupDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePackageGroupResult],
            error_mapper=update_package_group_error_mapper,
            request_options=request_options,
        )
