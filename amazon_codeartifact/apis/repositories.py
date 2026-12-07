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
from ..errors.associate_external_connection_error import (
    AssociateExternalConnectionErrorBody,
    associate_external_connection_error_mapper,
)
from ..errors.create_repository_error import CreateRepositoryErrorBody, create_repository_error_mapper
from ..errors.delete_repository_error import DeleteRepositoryErrorBody, delete_repository_error_mapper
from ..errors.delete_repository_permissions_policy_error import (
    DeleteRepositoryPermissionsPolicyErrorBody,
    delete_repository_permissions_policy_error_mapper,
)
from ..errors.describe_repository_error import DescribeRepositoryErrorBody, describe_repository_error_mapper
from ..errors.disassociate_external_connection_error import (
    DisassociateExternalConnectionErrorBody,
    disassociate_external_connection_error_mapper,
)
from ..errors.get_repository_endpoint_error import GetRepositoryEndpointErrorBody, get_repository_endpoint_error_mapper
from ..errors.get_repository_permissions_policy_error import (
    GetRepositoryPermissionsPolicyErrorBody,
    get_repository_permissions_policy_error_mapper,
)
from ..errors.list_repositories_error import ListRepositoriesErrorBody, list_repositories_error_mapper
from ..errors.put_repository_permissions_policy_error import (
    PutRepositoryPermissionsPolicyErrorBody,
    put_repository_permissions_policy_error_mapper,
)
from ..errors.update_repository_error import UpdateRepositoryErrorBody, update_repository_error_mapper
from ..models.associate_external_connection_result import AssociateExternalConnectionResult
from ..models.create_repository_result import CreateRepositoryResult
from ..models.delete_repository_permissions_policy_result import DeleteRepositoryPermissionsPolicyResult
from ..models.delete_repository_result import DeleteRepositoryResult
from ..models.describe_repository_result import DescribeRepositoryResult
from ..models.disassociate_external_connection_result import DisassociateExternalConnectionResult
from ..models.enums.endpoint_type import EndpointTypeOrStr
from ..models.enums.format_get_associated_package_group import FormatGetAssociatedPackageGroupOrStr
from ..models.get_repository_endpoint_result import GetRepositoryEndpointResult
from ..models.get_repository_permissions_policy_result import GetRepositoryPermissionsPolicyResult
from ..models.list_repositories_result import ListRepositoriesResult
from ..models.put_repository_permissions_policy_result import PutRepositoryPermissionsPolicyResult
from ..models.update_repository_result import UpdateRepositoryResult
from ..models.v1_repository_permissions_policy_request import (
    V1RepositoryPermissionsPolicyRequest,
    V1RepositoryPermissionsPolicyRequestDict,
)
from ..models.v1_repository_request import V1RepositoryRequest, V1RepositoryRequestDict
from ..models.v1_repository_request_update_repository import (
    V1RepositoryRequestUpdateRepository,
    V1RepositoryRequestUpdateRepositoryDict,
)
from ..server.server import Server


class Repositories:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RepositoriesWithRawResponse(client, server, auth)

    def associate_external_connection(
        self,
        domain: str,
        repository: str,
        external_connection: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateExternalConnectionResult:
        """Adds an existing external connection to a repository. One external connection is allowed per repository. A
        repository can have one or more upstream repositories, or an external connection.

        Args:
            domain: The name of the domain that contains the repository.
            repository: The name of the repository to which the external connection is added.
            external_connection: The name of the external connection to add to the repository. The following values are
                supported: public:npmjs - for the npm public repository. public:nuget-org - for the NuGet Gallery.
                public:pypi - for the Python Package Index. public:maven-central - for Maven Central.
                public:maven-googleandroid - for the Google Android repository. public:maven-gradleplugins - for the
                Gradle plugins repository. public:maven-commonsware - for the CommonsWare Android repository.
                public:maven-clojars - for the Clojars repository. public:ruby-gems-org - for RubyGems.org.
                public:crates-io - for Crates.io.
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
            self._with_raw_response.associate_external_connection(
                domain, repository, external_connection, domain_owner=domain_owner, request_options=request_options
            ),
        )

    def create_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryRequest | V1RepositoryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRepositoryResult:
        """Creates a repository.

        Args:
            domain: The name of the domain that contains the created repository.
            repository: The name of the repository to create.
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
            self._with_raw_response.create_repository(
                domain, repository, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    def delete_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteRepositoryResult:
        """Deletes a repository.

        Args:
            domain: The name of the domain that contains the repository to delete.
            repository: The name of the repository to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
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
            self._with_raw_response.delete_repository(
                domain, repository, domain_owner=domain_owner, request_options=request_options
            ),
        )

    def delete_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        policy_revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteRepositoryPermissionsPolicyResult:
        """Deletes the resource policy that is set on a repository. After a resource policy is deleted, the permissions
        allowed and denied by the deleted policy are removed. The effect of deleting a resource policy might not be
        immediate. Use DeleteRepositoryPermissionsPolicy with caution. After a policy is deleted, Amazon Web Services
        users, roles, and accounts lose permissions to perform the repository actions granted by the deleted policy.

        Args:
            domain: The name of the domain that contains the repository associated with the resource policy to be
                deleted.
            repository: The name of the repository that is associated with the resource policy to be deleted
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            policy_revision: The revision of the repository's resource policy to be deleted. This revision is used for
                optimistic locking, which prevents others from accidentally overwriting your changes to the repository's
                resource policy.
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
            self._with_raw_response.delete_repository_permissions_policy(
                domain,
                repository,
                domain_owner=domain_owner,
                policy_revision=policy_revision,
                request_options=request_options,
            ),
        )

    def describe_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeRepositoryResult:
        """Returns a RepositoryDescription object that contains detailed information about the requested repository.

        Args:
            domain: The name of the domain that contains the repository to describe.
            repository: A string that specifies the name of the requested repository.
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
            self._with_raw_response.describe_repository(
                domain, repository, domain_owner=domain_owner, request_options=request_options
            ),
        )

    def disassociate_external_connection(
        self,
        domain: str,
        repository: str,
        external_connection: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisassociateExternalConnectionResult:
        """Removes an existing external connection from a repository.

        Args:
            domain: The name of the domain that contains the repository from which to remove the external repository.
            repository: The name of the repository from which the external connection will be removed.
            external_connection: The name of the external connection to be removed from the repository.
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
            self._with_raw_response.disassociate_external_connection(
                domain, repository, external_connection, domain_owner=domain_owner, request_options=request_options
            ),
        )

    def get_repository_endpoint(
        self,
        domain: str,
        repository: str,
        format_: FormatGetAssociatedPackageGroupOrStr,
        *,
        domain_owner: str | None = None,
        endpoint_type: EndpointTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRepositoryEndpointResult:
        """Returns the endpoint of a repository for a specific package format. A repository has one endpoint for each
        package format: cargo generic maven npm nuget pypi ruby swift

        Args:
            domain: The name of the domain that contains the repository.
            repository: The name of the repository.
            format_: Returns which endpoint of a repository to return. A repository has one endpoint for each package
                format.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain that
                contains the repository. It does not include dashes or spaces.
            endpoint_type: A string that specifies the type of endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_repository_endpoint(
                domain,
                repository,
                format_,
                domain_owner=domain_owner,
                endpoint_type=endpoint_type,
                request_options=request_options,
            ),
        )

    def get_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRepositoryPermissionsPolicyResult:
        """Returns the resource policy that is set on a repository.

        Args:
            domain: The name of the domain containing the repository whose associated resource policy is to be
                retrieved.
            repository: The name of the repository whose associated resource policy is to be retrieved.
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
            self._with_raw_response.get_repository_permissions_policy(
                domain, repository, domain_owner=domain_owner, request_options=request_options
            ),
        )

    def list_repositories(
        self,
        *,
        repository_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRepositoriesResult:
        """Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository
        in the specified Amazon Web Services account and that matches the input parameters.

        Args:
            repository_prefix: A prefix used to filter returned repositories. Only repositories with names that start
                with repositoryPrefix are returned.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_repositories(
                repository_prefix=repository_prefix,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def put_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutRepositoryPermissionsPolicyResult:
        """Sets the resource policy on a repository that specifies permissions to access it. When you call
        PutRepositoryPermissionsPolicy, the resource policy on the repository is ignored when evaluting permissions.
        This ensures that the owner of a repository cannot lock themselves out of the repository, which would prevent
        them from being able to update the resource policy.

        Args:
            domain: The name of the domain containing the repository to set the resource policy on.
            repository: The name of the repository to set the resource policy on.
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
            self._with_raw_response.put_repository_permissions_policy(
                domain, repository, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    def update_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRepositoryResult:
        """Update the properties of a repository.

        Args:
            domain: The name of the domain associated with the repository to update.
            repository: The name of the repository to update.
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
            self._with_raw_response.update_repository(
                domain, repository, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RepositoriesWithRawResponse:
        return self._with_raw_response


class AsyncRepositories:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRepositoriesWithRawResponse(client, server, auth)

    async def associate_external_connection(
        self,
        domain: str,
        repository: str,
        external_connection: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateExternalConnectionResult:
        """Adds an existing external connection to a repository. One external connection is allowed per repository. A
        repository can have one or more upstream repositories, or an external connection.

        Args:
            domain: The name of the domain that contains the repository.
            repository: The name of the repository to which the external connection is added.
            external_connection: The name of the external connection to add to the repository. The following values are
                supported: public:npmjs - for the npm public repository. public:nuget-org - for the NuGet Gallery.
                public:pypi - for the Python Package Index. public:maven-central - for Maven Central.
                public:maven-googleandroid - for the Google Android repository. public:maven-gradleplugins - for the
                Gradle plugins repository. public:maven-commonsware - for the CommonsWare Android repository.
                public:maven-clojars - for the Clojars repository. public:ruby-gems-org - for RubyGems.org.
                public:crates-io - for Crates.io.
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
            await self._with_raw_response.associate_external_connection(
                domain, repository, external_connection, domain_owner=domain_owner, request_options=request_options
            ),
        )

    async def create_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryRequest | V1RepositoryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRepositoryResult:
        """Creates a repository.

        Args:
            domain: The name of the domain that contains the created repository.
            repository: The name of the repository to create.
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
            await self._with_raw_response.create_repository(
                domain, repository, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    async def delete_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteRepositoryResult:
        """Deletes a repository.

        Args:
            domain: The name of the domain that contains the repository to delete.
            repository: The name of the repository to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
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
            await self._with_raw_response.delete_repository(
                domain, repository, domain_owner=domain_owner, request_options=request_options
            ),
        )

    async def delete_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        policy_revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteRepositoryPermissionsPolicyResult:
        """Deletes the resource policy that is set on a repository. After a resource policy is deleted, the permissions
        allowed and denied by the deleted policy are removed. The effect of deleting a resource policy might not be
        immediate. Use DeleteRepositoryPermissionsPolicy with caution. After a policy is deleted, Amazon Web Services
        users, roles, and accounts lose permissions to perform the repository actions granted by the deleted policy.

        Args:
            domain: The name of the domain that contains the repository associated with the resource policy to be
                deleted.
            repository: The name of the repository that is associated with the resource policy to be deleted
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            policy_revision: The revision of the repository's resource policy to be deleted. This revision is used for
                optimistic locking, which prevents others from accidentally overwriting your changes to the repository's
                resource policy.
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
            await self._with_raw_response.delete_repository_permissions_policy(
                domain,
                repository,
                domain_owner=domain_owner,
                policy_revision=policy_revision,
                request_options=request_options,
            ),
        )

    async def describe_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeRepositoryResult:
        """Returns a RepositoryDescription object that contains detailed information about the requested repository.

        Args:
            domain: The name of the domain that contains the repository to describe.
            repository: A string that specifies the name of the requested repository.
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
            await self._with_raw_response.describe_repository(
                domain, repository, domain_owner=domain_owner, request_options=request_options
            ),
        )

    async def disassociate_external_connection(
        self,
        domain: str,
        repository: str,
        external_connection: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociateExternalConnectionResult:
        """Removes an existing external connection from a repository.

        Args:
            domain: The name of the domain that contains the repository from which to remove the external repository.
            repository: The name of the repository from which the external connection will be removed.
            external_connection: The name of the external connection to be removed from the repository.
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
            await self._with_raw_response.disassociate_external_connection(
                domain, repository, external_connection, domain_owner=domain_owner, request_options=request_options
            ),
        )

    async def get_repository_endpoint(
        self,
        domain: str,
        repository: str,
        format_: FormatGetAssociatedPackageGroupOrStr,
        *,
        domain_owner: str | None = None,
        endpoint_type: EndpointTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRepositoryEndpointResult:
        """Returns the endpoint of a repository for a specific package format. A repository has one endpoint for each
        package format: cargo generic maven npm nuget pypi ruby swift

        Args:
            domain: The name of the domain that contains the repository.
            repository: The name of the repository.
            format_: Returns which endpoint of a repository to return. A repository has one endpoint for each package
                format.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain that
                contains the repository. It does not include dashes or spaces.
            endpoint_type: A string that specifies the type of endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_repository_endpoint(
                domain,
                repository,
                format_,
                domain_owner=domain_owner,
                endpoint_type=endpoint_type,
                request_options=request_options,
            ),
        )

    async def get_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRepositoryPermissionsPolicyResult:
        """Returns the resource policy that is set on a repository.

        Args:
            domain: The name of the domain containing the repository whose associated resource policy is to be
                retrieved.
            repository: The name of the repository whose associated resource policy is to be retrieved.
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
            await self._with_raw_response.get_repository_permissions_policy(
                domain, repository, domain_owner=domain_owner, request_options=request_options
            ),
        )

    async def list_repositories(
        self,
        *,
        repository_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRepositoriesResult:
        """Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository
        in the specified Amazon Web Services account and that matches the input parameters.

        Args:
            repository_prefix: A prefix used to filter returned repositories. Only repositories with names that start
                with repositoryPrefix are returned.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_repositories(
                repository_prefix=repository_prefix,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def put_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutRepositoryPermissionsPolicyResult:
        """Sets the resource policy on a repository that specifies permissions to access it. When you call
        PutRepositoryPermissionsPolicy, the resource policy on the repository is ignored when evaluting permissions.
        This ensures that the owner of a repository cannot lock themselves out of the repository, which would prevent
        them from being able to update the resource policy.

        Args:
            domain: The name of the domain containing the repository to set the resource policy on.
            repository: The name of the repository to set the resource policy on.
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
            await self._with_raw_response.put_repository_permissions_policy(
                domain, repository, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    async def update_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRepositoryResult:
        """Update the properties of a repository.

        Args:
            domain: The name of the domain associated with the repository to update.
            repository: The name of the repository to update.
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
            await self._with_raw_response.update_repository(
                domain, repository, domain_owner=domain_owner, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRepositoriesWithRawResponse:
        return self._with_raw_response


class RepositoriesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_external_connection(
        self,
        domain: str,
        repository: str,
        external_connection: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateExternalConnectionResult, AssociateExternalConnectionErrorBody]:
        """Adds an existing external connection to a repository. One external connection is allowed per repository. A
        repository can have one or more upstream repositories, or an external connection.

        Args:
            domain: The name of the domain that contains the repository.
            repository: The name of the repository to which the external connection is added.
            external_connection: The name of the external connection to add to the repository. The following values are
                supported: public:npmjs - for the npm public repository. public:nuget-org - for the NuGet Gallery.
                public:pypi - for the Python Package Index. public:maven-central - for Maven Central.
                public:maven-googleandroid - for the Google Android repository. public:maven-gradleplugins - for the
                Gradle plugins repository. public:maven-commonsware - for the CommonsWare Android repository.
                public:maven-clojars - for the Clojars repository. public:ruby-gems-org - for RubyGems.org.
                public:crates-io - for Crates.io.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/repository/external-connection"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str]("external-connection", external_connection),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateExternalConnectionResult],
            error_mapper=associate_external_connection_error_mapper,
            request_options=request_options,
        )

    def create_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryRequest | V1RepositoryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRepositoryResult, CreateRepositoryErrorBody]:
        """Creates a repository.

        Args:
            domain: The name of the domain that contains the created repository.
            repository: The name of the repository to create.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/repository"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1RepositoryRequest | V1RepositoryRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRepositoryResult],
            error_mapper=create_repository_error_mapper,
            request_options=request_options,
        )

    def delete_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteRepositoryResult, DeleteRepositoryErrorBody]:
        """Deletes a repository.

        Args:
            domain: The name of the domain that contains the repository to delete.
            repository: The name of the repository to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/repository"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteRepositoryResult],
            error_mapper=delete_repository_error_mapper,
            request_options=request_options,
        )

    def delete_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        policy_revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteRepositoryPermissionsPolicyResult, DeleteRepositoryPermissionsPolicyErrorBody]:
        """Deletes the resource policy that is set on a repository. After a resource policy is deleted, the permissions
        allowed and denied by the deleted policy are removed. The effect of deleting a resource policy might not be
        immediate. Use DeleteRepositoryPermissionsPolicy with caution. After a policy is deleted, Amazon Web Services
        users, roles, and accounts lose permissions to perform the repository actions granted by the deleted policy.

        Args:
            domain: The name of the domain that contains the repository associated with the resource policy to be
                deleted.
            repository: The name of the repository that is associated with the resource policy to be deleted
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            policy_revision: The revision of the repository's resource policy to be deleted. This revision is used for
                optimistic locking, which prevents others from accidentally overwriting your changes to the repository's
                resource policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/repository/permissions/policies"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("policy-revision", policy_revision),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteRepositoryPermissionsPolicyResult],
            error_mapper=delete_repository_permissions_policy_error_mapper,
            request_options=request_options,
        )

    def describe_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeRepositoryResult, DescribeRepositoryErrorBody]:
        """Returns a RepositoryDescription object that contains detailed information about the requested repository.

        Args:
            domain: The name of the domain that contains the repository to describe.
            repository: A string that specifies the name of the requested repository.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/repository"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeRepositoryResult],
            error_mapper=describe_repository_error_mapper,
            request_options=request_options,
        )

    def disassociate_external_connection(
        self,
        domain: str,
        repository: str,
        external_connection: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateExternalConnectionResult, DisassociateExternalConnectionErrorBody]:
        """Removes an existing external connection from a repository.

        Args:
            domain: The name of the domain that contains the repository from which to remove the external repository.
            repository: The name of the repository from which the external connection will be removed.
            external_connection: The name of the external connection to be removed from the repository.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/repository/external-connection"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str]("external-connection", external_connection),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateExternalConnectionResult],
            error_mapper=disassociate_external_connection_error_mapper,
            request_options=request_options,
        )

    def get_repository_endpoint(
        self,
        domain: str,
        repository: str,
        format_: FormatGetAssociatedPackageGroupOrStr,
        *,
        domain_owner: str | None = None,
        endpoint_type: EndpointTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRepositoryEndpointResult, GetRepositoryEndpointErrorBody]:
        """Returns the endpoint of a repository for a specific package format. A repository has one endpoint for each
        package format: cargo generic maven npm nuget pypi ruby swift

        Args:
            domain: The name of the domain that contains the repository.
            repository: The name of the repository.
            format_: Returns which endpoint of a repository to return. A repository has one endpoint for each package
                format.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain that
                contains the repository. It does not include dashes or spaces.
            endpoint_type: A string that specifies the type of endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/repository/endpoint"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatGetAssociatedPackageGroupOrStr]("format", format_),
                param[str | None]("domain-owner", domain_owner),
                param[EndpointTypeOrStr | None]("endpointType", endpoint_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRepositoryEndpointResult],
            error_mapper=get_repository_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRepositoryPermissionsPolicyResult, GetRepositoryPermissionsPolicyErrorBody]:
        """Returns the resource policy that is set on a repository.

        Args:
            domain: The name of the domain containing the repository whose associated resource policy is to be
                retrieved.
            repository: The name of the repository whose associated resource policy is to be retrieved.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/repository/permissions/policy"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRepositoryPermissionsPolicyResult],
            error_mapper=get_repository_permissions_policy_error_mapper,
            request_options=request_options,
        )

    def list_repositories(
        self,
        *,
        repository_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRepositoriesResult, ListRepositoriesErrorBody]:
        """Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository
        in the specified Amazon Web Services account and that matches the input parameters.

        Args:
            repository_prefix: A prefix used to filter returned repositories. Only repositories with names that start
                with repositoryPrefix are returned.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/repositories"),
            query_params=[
                param[str | None]("repository-prefix", repository_prefix),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRepositoriesResult],
            error_mapper=list_repositories_error_mapper,
            request_options=request_options,
        )

    def put_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutRepositoryPermissionsPolicyResult, PutRepositoryPermissionsPolicyErrorBody]:
        """Sets the resource policy on a repository that specifies permissions to access it. When you call
        PutRepositoryPermissionsPolicy, the resource policy on the repository is ignored when evaluting permissions.
        This ensures that the owner of a repository cannot lock themselves out of the repository, which would prevent
        them from being able to update the resource policy.

        Args:
            domain: The name of the domain containing the repository to set the resource policy on.
            repository: The name of the repository to set the resource policy on.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/repository/permissions/policy"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutRepositoryPermissionsPolicyResult],
            error_mapper=put_repository_permissions_policy_error_mapper,
            request_options=request_options,
        )

    def update_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRepositoryResult, UpdateRepositoryErrorBody]:
        """Update the properties of a repository.

        Args:
            domain: The name of the domain associated with the repository to update.
            repository: The name of the repository to update.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/repository"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRepositoryResult],
            error_mapper=update_repository_error_mapper,
            request_options=request_options,
        )


class AsyncRepositoriesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_external_connection(
        self,
        domain: str,
        repository: str,
        external_connection: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateExternalConnectionResult, AssociateExternalConnectionErrorBody]:
        """Adds an existing external connection to a repository. One external connection is allowed per repository. A
        repository can have one or more upstream repositories, or an external connection.

        Args:
            domain: The name of the domain that contains the repository.
            repository: The name of the repository to which the external connection is added.
            external_connection: The name of the external connection to add to the repository. The following values are
                supported: public:npmjs - for the npm public repository. public:nuget-org - for the NuGet Gallery.
                public:pypi - for the Python Package Index. public:maven-central - for Maven Central.
                public:maven-googleandroid - for the Google Android repository. public:maven-gradleplugins - for the
                Gradle plugins repository. public:maven-commonsware - for the CommonsWare Android repository.
                public:maven-clojars - for the Clojars repository. public:ruby-gems-org - for RubyGems.org.
                public:crates-io - for Crates.io.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/repository/external-connection"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str]("external-connection", external_connection),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateExternalConnectionResult],
            error_mapper=associate_external_connection_error_mapper,
            request_options=request_options,
        )

    async def create_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryRequest | V1RepositoryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRepositoryResult, CreateRepositoryErrorBody]:
        """Creates a repository.

        Args:
            domain: The name of the domain that contains the created repository.
            repository: The name of the repository to create.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/repository"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1RepositoryRequest | V1RepositoryRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRepositoryResult],
            error_mapper=create_repository_error_mapper,
            request_options=request_options,
        )

    async def delete_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteRepositoryResult, DeleteRepositoryErrorBody]:
        """Deletes a repository.

        Args:
            domain: The name of the domain that contains the repository to delete.
            repository: The name of the repository to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/repository"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteRepositoryResult],
            error_mapper=delete_repository_error_mapper,
            request_options=request_options,
        )

    async def delete_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        policy_revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteRepositoryPermissionsPolicyResult, DeleteRepositoryPermissionsPolicyErrorBody]:
        """Deletes the resource policy that is set on a repository. After a resource policy is deleted, the permissions
        allowed and denied by the deleted policy are removed. The effect of deleting a resource policy might not be
        immediate. Use DeleteRepositoryPermissionsPolicy with caution. After a policy is deleted, Amazon Web Services
        users, roles, and accounts lose permissions to perform the repository actions granted by the deleted policy.

        Args:
            domain: The name of the domain that contains the repository associated with the resource policy to be
                deleted.
            repository: The name of the repository that is associated with the resource policy to be deleted
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            policy_revision: The revision of the repository's resource policy to be deleted. This revision is used for
                optimistic locking, which prevents others from accidentally overwriting your changes to the repository's
                resource policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/repository/permissions/policies"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("policy-revision", policy_revision),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteRepositoryPermissionsPolicyResult],
            error_mapper=delete_repository_permissions_policy_error_mapper,
            request_options=request_options,
        )

    async def describe_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeRepositoryResult, DescribeRepositoryErrorBody]:
        """Returns a RepositoryDescription object that contains detailed information about the requested repository.

        Args:
            domain: The name of the domain that contains the repository to describe.
            repository: A string that specifies the name of the requested repository.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/repository"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeRepositoryResult],
            error_mapper=describe_repository_error_mapper,
            request_options=request_options,
        )

    async def disassociate_external_connection(
        self,
        domain: str,
        repository: str,
        external_connection: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateExternalConnectionResult, DisassociateExternalConnectionErrorBody]:
        """Removes an existing external connection from a repository.

        Args:
            domain: The name of the domain that contains the repository from which to remove the external repository.
            repository: The name of the repository from which the external connection will be removed.
            external_connection: The name of the external connection to be removed from the repository.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/repository/external-connection"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str]("external-connection", external_connection),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateExternalConnectionResult],
            error_mapper=disassociate_external_connection_error_mapper,
            request_options=request_options,
        )

    async def get_repository_endpoint(
        self,
        domain: str,
        repository: str,
        format_: FormatGetAssociatedPackageGroupOrStr,
        *,
        domain_owner: str | None = None,
        endpoint_type: EndpointTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRepositoryEndpointResult, GetRepositoryEndpointErrorBody]:
        """Returns the endpoint of a repository for a specific package format. A repository has one endpoint for each
        package format: cargo generic maven npm nuget pypi ruby swift

        Args:
            domain: The name of the domain that contains the repository.
            repository: The name of the repository.
            format_: Returns which endpoint of a repository to return. A repository has one endpoint for each package
                format.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain that
                contains the repository. It does not include dashes or spaces.
            endpoint_type: A string that specifies the type of endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/repository/endpoint"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[FormatGetAssociatedPackageGroupOrStr]("format", format_),
                param[str | None]("domain-owner", domain_owner),
                param[EndpointTypeOrStr | None]("endpointType", endpoint_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRepositoryEndpointResult],
            error_mapper=get_repository_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRepositoryPermissionsPolicyResult, GetRepositoryPermissionsPolicyErrorBody]:
        """Returns the resource policy that is set on a repository.

        Args:
            domain: The name of the domain containing the repository whose associated resource policy is to be
                retrieved.
            repository: The name of the repository whose associated resource policy is to be retrieved.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/repository/permissions/policy"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRepositoryPermissionsPolicyResult],
            error_mapper=get_repository_permissions_policy_error_mapper,
            request_options=request_options,
        )

    async def list_repositories(
        self,
        *,
        repository_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRepositoriesResult, ListRepositoriesErrorBody]:
        """Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository
        in the specified Amazon Web Services account and that matches the input parameters.

        Args:
            repository_prefix: A prefix used to filter returned repositories. Only repositories with names that start
                with repositoryPrefix are returned.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/repositories"),
            query_params=[
                param[str | None]("repository-prefix", repository_prefix),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRepositoriesResult],
            error_mapper=list_repositories_error_mapper,
            request_options=request_options,
        )

    async def put_repository_permissions_policy(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutRepositoryPermissionsPolicyResult, PutRepositoryPermissionsPolicyErrorBody]:
        """Sets the resource policy on a repository that specifies permissions to access it. When you call
        PutRepositoryPermissionsPolicy, the resource policy on the repository is ignored when evaluting permissions.
        This ensures that the owner of a repository cannot lock themselves out of the repository, which would prevent
        them from being able to update the resource policy.

        Args:
            domain: The name of the domain containing the repository to set the resource policy on.
            repository: The name of the repository to set the resource policy on.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/repository/permissions/policy"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1RepositoryPermissionsPolicyRequest | V1RepositoryPermissionsPolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutRepositoryPermissionsPolicyResult],
            error_mapper=put_repository_permissions_policy_error_mapper,
            request_options=request_options,
        )

    async def update_repository(
        self,
        domain: str,
        repository: str,
        *,
        domain_owner: str | None = None,
        body: V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRepositoryResult, UpdateRepositoryErrorBody]:
        """Update the properties of a repository.

        Args:
            domain: The name of the domain associated with the repository to update.
            repository: The name of the repository to update.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/repository"),
            query_params=[
                param[str]("domain", domain),
                param[str]("repository", repository),
                param[str | None]("domain-owner", domain_owner),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1RepositoryRequestUpdateRepository | V1RepositoryRequestUpdateRepositoryDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRepositoryResult],
            error_mapper=update_repository_error_mapper,
            request_options=request_options,
        )
