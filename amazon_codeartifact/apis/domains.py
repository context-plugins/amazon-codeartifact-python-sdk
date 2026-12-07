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
from ..errors.create_domain2_error import CreateDomain2ErrorBody, create_domain2_error_mapper
from ..errors.delete_domain2_error import DeleteDomain2ErrorBody, delete_domain2_error_mapper
from ..errors.delete_domain_permissions_policy2_error import (
    DeleteDomainPermissionsPolicy2ErrorBody,
    delete_domain_permissions_policy2_error_mapper,
)
from ..errors.describe_domain2_error import DescribeDomain2ErrorBody, describe_domain2_error_mapper
from ..errors.get_domain_permissions_policy2_error import (
    GetDomainPermissionsPolicy2ErrorBody,
    get_domain_permissions_policy2_error_mapper,
)
from ..errors.list_domains_error import ListDomainsErrorBody, list_domains_error_mapper
from ..errors.list_repositories_in_domain2_error import (
    ListRepositoriesInDomain2ErrorBody,
    list_repositories_in_domain2_error_mapper,
)
from ..errors.put_domain_permissions_policy2_error import (
    PutDomainPermissionsPolicy2ErrorBody,
    put_domain_permissions_policy2_error_mapper,
)
from ..models.create_domain_result import CreateDomainResult
from ..models.delete_domain_permissions_policy_result import DeleteDomainPermissionsPolicyResult
from ..models.delete_domain_result import DeleteDomainResult
from ..models.describe_domain_result import DescribeDomainResult
from ..models.get_domain_permissions_policy_result import GetDomainPermissionsPolicyResult
from ..models.list_domains_result import ListDomainsResult
from ..models.list_repositories_in_domain_result import ListRepositoriesInDomainResult
from ..models.put_domain_permissions_policy_result import PutDomainPermissionsPolicyResult
from ..models.v1_domain_permissions_policy_request import (
    V1DomainPermissionsPolicyRequest,
    V1DomainPermissionsPolicyRequestDict,
)
from ..models.v1_domain_request import V1DomainRequest, V1DomainRequestDict
from ..models.v1_domains_request import V1DomainsRequest, V1DomainsRequestDict
from ..server.server import Server


class Domains:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainsWithRawResponse(client, server, auth)

    def create_domain2(
        self,
        domain: str,
        *,
        body: V1DomainRequest | V1DomainRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDomainResult:
        """Creates a domain. CodeArtifact domains make it easier to manage multiple repositories across an organization.
        You can use a domain to apply permissions across many repositories owned by different Amazon Web Services
        accounts. An asset is stored only once in a domain, even if it's in multiple repositories. Although you can have
        multiple domains, we recommend a single production domain that contains all published artifacts so that your
        development teams can find and share packages. You can use a second pre-production domain to test changes to the
        production domain configuration.

        Args:
            domain: The name of the domain to create. All domain names in an Amazon Web Services Region that are in the
                same Amazon Web Services account must be unique. The domain name is used as the prefix in DNS hostnames.
                Do not use sensitive information in a domain name because it is publicly discoverable.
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
        return unwrap(self._with_raw_response.create_domain2(domain, body=body, request_options=request_options))

    def delete_domain2(
        self, domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDomainResult:
        """Deletes a domain. You cannot delete a domain that contains repositories. If you want to delete a domain with
        repositories, first delete its repositories.

        Args:
            domain: The name of the domain to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_domain2(domain, domain_owner=domain_owner, request_options=request_options)
        )

    def delete_domain_permissions_policy2(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        policy_revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteDomainPermissionsPolicyResult:
        """Deletes the resource policy set on a domain.

        Args:
            domain: The name of the domain associated with the resource policy to be deleted.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            policy_revision: The current revision of the resource policy to be deleted. This revision is used for
                optimistic locking, which prevents others from overwriting your changes to the domain's resource policy.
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
            self._with_raw_response.delete_domain_permissions_policy2(
                domain, domain_owner=domain_owner, policy_revision=policy_revision, request_options=request_options
            ),
        )

    def describe_domain2(
        self, domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDomainResult:
        """Returns a DomainDescription object that contains information about the requested domain.

        Args:
            domain: A string that specifies the name of the requested domain.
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
            self._with_raw_response.describe_domain2(domain, domain_owner=domain_owner, request_options=request_options)
        )

    def get_domain_permissions_policy2(
        self, domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetDomainPermissionsPolicyResult:
        """Returns the resource policy attached to the specified domain. The policy is a resource-based policy, not an
        identity-based policy. For more information, see Identity-based policies and resource-based policies in the IAM
        User Guide.

        Args:
            domain: The name of the domain to which the resource policy is attached.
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
            self._with_raw_response.get_domain_permissions_policy2(
                domain, domain_owner=domain_owner, request_options=request_options
            ),
        )

    def list_domains(
        self,
        *,
        body: V1DomainsRequest | V1DomainsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDomainsResult:
        """Returns a list of DomainSummary objects for all domains owned by the Amazon Web Services account that makes
        this call. Each returned DomainSummary object contains information about a domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.list_domains(body=body, request_options=request_options))

    def list_repositories_in_domain2(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        administrator_account: str | None = None,
        repository_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRepositoriesInDomainResult:
        """Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository
        in the specified domain and that matches the input parameters.

        Args:
            domain: The name of the domain that contains the returned list of repositories.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            administrator_account: Filter the list of repositories to only include those that are managed by the Amazon
                Web Services account ID.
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
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_repositories_in_domain2(
                domain,
                domain_owner=domain_owner,
                administrator_account=administrator_account,
                repository_prefix=repository_prefix,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def put_domain_permissions_policy2(
        self,
        *,
        body: V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutDomainPermissionsPolicyResult:
        """Sets a resource policy on a domain that specifies permissions to access it. When you call
        PutDomainPermissionsPolicy, the resource policy on the domain is ignored when evaluting permissions. This
        ensures that the owner of a domain cannot lock themselves out of the domain, which would prevent them from being
        able to update the resource policy.

        Args:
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
            self._with_raw_response.put_domain_permissions_policy2(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DomainsWithRawResponse:
        return self._with_raw_response


class AsyncDomains:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainsWithRawResponse(client, server, auth)

    async def create_domain2(
        self,
        domain: str,
        *,
        body: V1DomainRequest | V1DomainRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDomainResult:
        """Creates a domain. CodeArtifact domains make it easier to manage multiple repositories across an organization.
        You can use a domain to apply permissions across many repositories owned by different Amazon Web Services
        accounts. An asset is stored only once in a domain, even if it's in multiple repositories. Although you can have
        multiple domains, we recommend a single production domain that contains all published artifacts so that your
        development teams can find and share packages. You can use a second pre-production domain to test changes to the
        production domain configuration.

        Args:
            domain: The name of the domain to create. All domain names in an Amazon Web Services Region that are in the
                same Amazon Web Services account must be unique. The domain name is used as the prefix in DNS hostnames.
                Do not use sensitive information in a domain name because it is publicly discoverable.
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
        return unwrap(await self._with_raw_response.create_domain2(domain, body=body, request_options=request_options))

    async def delete_domain2(
        self, domain: str, *, domain_owner: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDomainResult:
        """Deletes a domain. You cannot delete a domain that contains repositories. If you want to delete a domain with
        repositories, first delete its repositories.

        Args:
            domain: The name of the domain to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_domain2(
                domain, domain_owner=domain_owner, request_options=request_options
            ),
        )

    async def delete_domain_permissions_policy2(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        policy_revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteDomainPermissionsPolicyResult:
        """Deletes the resource policy set on a domain.

        Args:
            domain: The name of the domain associated with the resource policy to be deleted.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            policy_revision: The current revision of the resource policy to be deleted. This revision is used for
                optimistic locking, which prevents others from overwriting your changes to the domain's resource policy.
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
            await self._with_raw_response.delete_domain_permissions_policy2(
                domain, domain_owner=domain_owner, policy_revision=policy_revision, request_options=request_options
            ),
        )

    async def describe_domain2(
        self, domain: str, *, domain_owner: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDomainResult:
        """Returns a DomainDescription object that contains information about the requested domain.

        Args:
            domain: A string that specifies the name of the requested domain.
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
            await self._with_raw_response.describe_domain2(
                domain, domain_owner=domain_owner, request_options=request_options
            ),
        )

    async def get_domain_permissions_policy2(
        self, domain: str, *, domain_owner: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDomainPermissionsPolicyResult:
        """Returns the resource policy attached to the specified domain. The policy is a resource-based policy, not an
        identity-based policy. For more information, see Identity-based policies and resource-based policies in the IAM
        User Guide.

        Args:
            domain: The name of the domain to which the resource policy is attached.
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
            await self._with_raw_response.get_domain_permissions_policy2(
                domain, domain_owner=domain_owner, request_options=request_options
            ),
        )

    async def list_domains(
        self,
        *,
        body: V1DomainsRequest | V1DomainsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDomainsResult:
        """Returns a list of DomainSummary objects for all domains owned by the Amazon Web Services account that makes
        this call. Each returned DomainSummary object contains information about a domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_domains(body=body, request_options=request_options))

    async def list_repositories_in_domain2(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        administrator_account: str | None = None,
        repository_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRepositoriesInDomainResult:
        """Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository
        in the specified domain and that matches the input parameters.

        Args:
            domain: The name of the domain that contains the returned list of repositories.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            administrator_account: Filter the list of repositories to only include those that are managed by the Amazon
                Web Services account ID.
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
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_repositories_in_domain2(
                domain,
                domain_owner=domain_owner,
                administrator_account=administrator_account,
                repository_prefix=repository_prefix,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def put_domain_permissions_policy2(
        self,
        *,
        body: V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutDomainPermissionsPolicyResult:
        """Sets a resource policy on a domain that specifies permissions to access it. When you call
        PutDomainPermissionsPolicy, the resource policy on the domain is ignored when evaluting permissions. This
        ensures that the owner of a domain cannot lock themselves out of the domain, which would prevent them from being
        able to update the resource policy.

        Args:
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
            await self._with_raw_response.put_domain_permissions_policy2(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDomainsWithRawResponse:
        return self._with_raw_response


class DomainsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain2(
        self,
        domain: str,
        *,
        body: V1DomainRequest | V1DomainRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainResult, CreateDomain2ErrorBody]:
        """Creates a domain. CodeArtifact domains make it easier to manage multiple repositories across an organization.
        You can use a domain to apply permissions across many repositories owned by different Amazon Web Services
        accounts. An asset is stored only once in a domain, even if it's in multiple repositories. Although you can have
        multiple domains, we recommend a single production domain that contains all published artifacts so that your
        development teams can find and share packages. You can use a second pre-production domain to test changes to the
        production domain configuration.

        Args:
            domain: The name of the domain to create. All domain names in an Amazon Web Services Region that are in the
                same Amazon Web Services account must be unique. The domain name is used as the prefix in DNS hostnames.
                Do not use sensitive information in a domain name because it is publicly discoverable.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/domain"),
            query_params=[param[str]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DomainRequest | V1DomainRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDomainResult],
            error_mapper=create_domain2_error_mapper,
            request_options=request_options,
        )

    def delete_domain2(
        self, domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDomainResult, DeleteDomain2ErrorBody]:
        """Deletes a domain. You cannot delete a domain that contains repositories. If you want to delete a domain with
        repositories, first delete its repositories.

        Args:
            domain: The name of the domain to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/domain"),
            query_params=[param[str]("domain", domain), param[str | None]("domain-owner", domain_owner)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDomainResult],
            error_mapper=delete_domain2_error_mapper,
            request_options=request_options,
        )

    def delete_domain_permissions_policy2(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        policy_revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDomainPermissionsPolicyResult, DeleteDomainPermissionsPolicy2ErrorBody]:
        """Deletes the resource policy set on a domain.

        Args:
            domain: The name of the domain associated with the resource policy to be deleted.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            policy_revision: The current revision of the resource policy to be deleted. This revision is used for
                optimistic locking, which prevents others from overwriting your changes to the domain's resource policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/domain/permissions/policy"),
            query_params=[
                param[str]("domain", domain),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("policy-revision", policy_revision),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDomainPermissionsPolicyResult],
            error_mapper=delete_domain_permissions_policy2_error_mapper,
            request_options=request_options,
        )

    def describe_domain2(
        self, domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainResult, DescribeDomain2ErrorBody]:
        """Returns a DomainDescription object that contains information about the requested domain.

        Args:
            domain: A string that specifies the name of the requested domain.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/domain"),
            query_params=[param[str]("domain", domain), param[str | None]("domain-owner", domain_owner)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainResult],
            error_mapper=describe_domain2_error_mapper,
            request_options=request_options,
        )

    def get_domain_permissions_policy2(
        self, domain: str, *, domain_owner: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainPermissionsPolicyResult, GetDomainPermissionsPolicy2ErrorBody]:
        """Returns the resource policy attached to the specified domain. The policy is a resource-based policy, not an
        identity-based policy. For more information, see Identity-based policies and resource-based policies in the IAM
        User Guide.

        Args:
            domain: The name of the domain to which the resource policy is attached.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/domain/permissions/policy"),
            query_params=[param[str]("domain", domain), param[str | None]("domain-owner", domain_owner)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDomainPermissionsPolicyResult],
            error_mapper=get_domain_permissions_policy2_error_mapper,
            request_options=request_options,
        )

    def list_domains(
        self,
        *,
        body: V1DomainsRequest | V1DomainsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainsResult, ListDomainsErrorBody]:
        """Returns a list of DomainSummary objects for all domains owned by the Amazon Web Services account that makes
        this call. Each returned DomainSummary object contains information about a domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/domains"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DomainsRequest | V1DomainsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDomainsResult],
            error_mapper=list_domains_error_mapper,
            request_options=request_options,
        )

    def list_repositories_in_domain2(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        administrator_account: str | None = None,
        repository_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRepositoriesInDomainResult, ListRepositoriesInDomain2ErrorBody]:
        """Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository
        in the specified domain and that matches the input parameters.

        Args:
            domain: The name of the domain that contains the returned list of repositories.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            administrator_account: Filter the list of repositories to only include those that are managed by the Amazon
                Web Services account ID.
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
            url_template=self._server.default("/v1/domain/repositories"),
            query_params=[
                param[str]("domain", domain),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("administrator-account", administrator_account),
                param[str | None]("repository-prefix", repository_prefix),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRepositoriesInDomainResult],
            error_mapper=list_repositories_in_domain2_error_mapper,
            request_options=request_options,
        )

    def put_domain_permissions_policy2(
        self,
        *,
        body: V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutDomainPermissionsPolicyResult, PutDomainPermissionsPolicy2ErrorBody]:
        """Sets a resource policy on a domain that specifies permissions to access it. When you call
        PutDomainPermissionsPolicy, the resource policy on the domain is ignored when evaluting permissions. This
        ensures that the owner of a domain cannot lock themselves out of the domain, which would prevent them from being
        able to update the resource policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/domain/permissions/policy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutDomainPermissionsPolicyResult],
            error_mapper=put_domain_permissions_policy2_error_mapper,
            request_options=request_options,
        )


class AsyncDomainsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain2(
        self,
        domain: str,
        *,
        body: V1DomainRequest | V1DomainRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainResult, CreateDomain2ErrorBody]:
        """Creates a domain. CodeArtifact domains make it easier to manage multiple repositories across an organization.
        You can use a domain to apply permissions across many repositories owned by different Amazon Web Services
        accounts. An asset is stored only once in a domain, even if it's in multiple repositories. Although you can have
        multiple domains, we recommend a single production domain that contains all published artifacts so that your
        development teams can find and share packages. You can use a second pre-production domain to test changes to the
        production domain configuration.

        Args:
            domain: The name of the domain to create. All domain names in an Amazon Web Services Region that are in the
                same Amazon Web Services account must be unique. The domain name is used as the prefix in DNS hostnames.
                Do not use sensitive information in a domain name because it is publicly discoverable.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/domain"),
            query_params=[param[str]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DomainRequest | V1DomainRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDomainResult],
            error_mapper=create_domain2_error_mapper,
            request_options=request_options,
        )

    async def delete_domain2(
        self, domain: str, *, domain_owner: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDomainResult, DeleteDomain2ErrorBody]:
        """Deletes a domain. You cannot delete a domain that contains repositories. If you want to delete a domain with
        repositories, first delete its repositories.

        Args:
            domain: The name of the domain to delete.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/domain"),
            query_params=[param[str]("domain", domain), param[str | None]("domain-owner", domain_owner)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDomainResult],
            error_mapper=delete_domain2_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_permissions_policy2(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        policy_revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDomainPermissionsPolicyResult, DeleteDomainPermissionsPolicy2ErrorBody]:
        """Deletes the resource policy set on a domain.

        Args:
            domain: The name of the domain associated with the resource policy to be deleted.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            policy_revision: The current revision of the resource policy to be deleted. This revision is used for
                optimistic locking, which prevents others from overwriting your changes to the domain's resource policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/domain/permissions/policy"),
            query_params=[
                param[str]("domain", domain),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("policy-revision", policy_revision),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDomainPermissionsPolicyResult],
            error_mapper=delete_domain_permissions_policy2_error_mapper,
            request_options=request_options,
        )

    async def describe_domain2(
        self, domain: str, *, domain_owner: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainResult, DescribeDomain2ErrorBody]:
        """Returns a DomainDescription object that contains information about the requested domain.

        Args:
            domain: A string that specifies the name of the requested domain.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/domain"),
            query_params=[param[str]("domain", domain), param[str | None]("domain-owner", domain_owner)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainResult],
            error_mapper=describe_domain2_error_mapper,
            request_options=request_options,
        )

    async def get_domain_permissions_policy2(
        self, domain: str, *, domain_owner: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainPermissionsPolicyResult, GetDomainPermissionsPolicy2ErrorBody]:
        """Returns the resource policy attached to the specified domain. The policy is a resource-based policy, not an
        identity-based policy. For more information, see Identity-based policies and resource-based policies in the IAM
        User Guide.

        Args:
            domain: The name of the domain to which the resource policy is attached.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/domain/permissions/policy"),
            query_params=[param[str]("domain", domain), param[str | None]("domain-owner", domain_owner)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDomainPermissionsPolicyResult],
            error_mapper=get_domain_permissions_policy2_error_mapper,
            request_options=request_options,
        )

    async def list_domains(
        self,
        *,
        body: V1DomainsRequest | V1DomainsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainsResult, ListDomainsErrorBody]:
        """Returns a list of DomainSummary objects for all domains owned by the Amazon Web Services account that makes
        this call. Each returned DomainSummary object contains information about a domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/domains"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DomainsRequest | V1DomainsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDomainsResult],
            error_mapper=list_domains_error_mapper,
            request_options=request_options,
        )

    async def list_repositories_in_domain2(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        administrator_account: str | None = None,
        repository_prefix: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRepositoriesInDomainResult, ListRepositoriesInDomain2ErrorBody]:
        """Returns a list of RepositorySummary objects. Each RepositorySummary contains information about a repository
        in the specified domain and that matches the input parameters.

        Args:
            domain: The name of the domain that contains the returned list of repositories.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            administrator_account: Filter the list of repositories to only include those that are managed by the Amazon
                Web Services account ID.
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
            url_template=self._server.default("/v1/domain/repositories"),
            query_params=[
                param[str]("domain", domain),
                param[str | None]("domain-owner", domain_owner),
                param[str | None]("administrator-account", administrator_account),
                param[str | None]("repository-prefix", repository_prefix),
                param[int | None]("max-results", max_results),
                param[str | None]("next-token", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRepositoriesInDomainResult],
            error_mapper=list_repositories_in_domain2_error_mapper,
            request_options=request_options,
        )

    async def put_domain_permissions_policy2(
        self,
        *,
        body: V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutDomainPermissionsPolicyResult, PutDomainPermissionsPolicy2ErrorBody]:
        """Sets a resource policy on a domain that specifies permissions to access it. When you call
        PutDomainPermissionsPolicy, the resource policy on the domain is ignored when evaluting permissions. This
        ensures that the owner of a domain cannot lock themselves out of the domain, which would prevent them from being
        able to update the resource policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/domain/permissions/policy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DomainPermissionsPolicyRequest | V1DomainPermissionsPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutDomainPermissionsPolicyResult],
            error_mapper=put_domain_permissions_policy2_error_mapper,
            request_options=request_options,
        )
