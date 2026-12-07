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
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_authorization_token_error import GetAuthorizationTokenErrorBody, get_authorization_token_error_mapper
from ..models.get_authorization_token_result import GetAuthorizationTokenResult
from ..server.server import Server


class AuthorizationToken:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AuthorizationTokenWithRawResponse(client, server, auth)

    def get_authorization_token(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        duration: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAuthorizationTokenResult:
        """Generates a temporary authorization token for accessing repositories in the domain. This API requires the
        codeartifact:GetAuthorizationToken and sts:GetServiceBearerToken permissions. For more information about
        authorization tokens, see CodeArtifact authentication and tokens. CodeArtifact authorization tokens are valid
        for a period of 12 hours when created with the login command. You can call login periodically to refresh the
        token. When you create an authorization token with the GetAuthorizationToken API, you can set a custom
        authorization period, up to a maximum of 12 hours, with the durationSeconds parameter. The authorization period
        begins after login or GetAuthorizationToken is called. If login or GetAuthorizationToken is called while
        assuming a role, the token lifetime is independent of the maximum session duration of the role. For example, if
        you call sts assume-role and specify a session duration of 15 minutes, then generate a CodeArtifact
        authorization token, the token will be valid for the full authorization period even though this is longer than
        the 15-minute session duration. See Using IAM Roles for more information on controlling session duration.

        Args:
            domain: The name of the domain that is in scope for the generated authorization token.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            duration: The time, in seconds, that the generated authorization token is valid. Valid values are 0 and any
                number between 900 (15 minutes) and 43200 (12 hours). A value of 0 will set the expiration of the
                authorization token to the same expiration of the user's role's temporary credentials.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_authorization_token(
                domain, domain_owner=domain_owner, duration=duration, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AuthorizationTokenWithRawResponse:
        return self._with_raw_response


class AsyncAuthorizationToken:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAuthorizationTokenWithRawResponse(client, server, auth)

    async def get_authorization_token(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        duration: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAuthorizationTokenResult:
        """Generates a temporary authorization token for accessing repositories in the domain. This API requires the
        codeartifact:GetAuthorizationToken and sts:GetServiceBearerToken permissions. For more information about
        authorization tokens, see CodeArtifact authentication and tokens. CodeArtifact authorization tokens are valid
        for a period of 12 hours when created with the login command. You can call login periodically to refresh the
        token. When you create an authorization token with the GetAuthorizationToken API, you can set a custom
        authorization period, up to a maximum of 12 hours, with the durationSeconds parameter. The authorization period
        begins after login or GetAuthorizationToken is called. If login or GetAuthorizationToken is called while
        assuming a role, the token lifetime is independent of the maximum session duration of the role. For example, if
        you call sts assume-role and specify a session duration of 15 minutes, then generate a CodeArtifact
        authorization token, the token will be valid for the full authorization period even though this is longer than
        the 15-minute session duration. See Using IAM Roles for more information on controlling session duration.

        Args:
            domain: The name of the domain that is in scope for the generated authorization token.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            duration: The time, in seconds, that the generated authorization token is valid. Valid values are 0 and any
                number between 900 (15 minutes) and 43200 (12 hours). A value of 0 will set the expiration of the
                authorization token to the same expiration of the user's role's temporary credentials.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_authorization_token(
                domain, domain_owner=domain_owner, duration=duration, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAuthorizationTokenWithRawResponse:
        return self._with_raw_response


class AuthorizationTokenWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_authorization_token(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        duration: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAuthorizationTokenResult, GetAuthorizationTokenErrorBody]:
        """Generates a temporary authorization token for accessing repositories in the domain. This API requires the
        codeartifact:GetAuthorizationToken and sts:GetServiceBearerToken permissions. For more information about
        authorization tokens, see CodeArtifact authentication and tokens. CodeArtifact authorization tokens are valid
        for a period of 12 hours when created with the login command. You can call login periodically to refresh the
        token. When you create an authorization token with the GetAuthorizationToken API, you can set a custom
        authorization period, up to a maximum of 12 hours, with the durationSeconds parameter. The authorization period
        begins after login or GetAuthorizationToken is called. If login or GetAuthorizationToken is called while
        assuming a role, the token lifetime is independent of the maximum session duration of the role. For example, if
        you call sts assume-role and specify a session duration of 15 minutes, then generate a CodeArtifact
        authorization token, the token will be valid for the full authorization period even though this is longer than
        the 15-minute session duration. See Using IAM Roles for more information on controlling session duration.

        Args:
            domain: The name of the domain that is in scope for the generated authorization token.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            duration: The time, in seconds, that the generated authorization token is valid. Valid values are 0 and any
                number between 900 (15 minutes) and 43200 (12 hours). A value of 0 will set the expiration of the
                authorization token to the same expiration of the user's role's temporary credentials.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/authorization-token"),
            query_params=[
                param[str]("domain", domain),
                param[str | None]("domain-owner", domain_owner),
                param[int | None]("duration", duration),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAuthorizationTokenResult],
            error_mapper=get_authorization_token_error_mapper,
            request_options=request_options,
        )


class AsyncAuthorizationTokenWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_authorization_token(
        self,
        domain: str,
        *,
        domain_owner: str | None = None,
        duration: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAuthorizationTokenResult, GetAuthorizationTokenErrorBody]:
        """Generates a temporary authorization token for accessing repositories in the domain. This API requires the
        codeartifact:GetAuthorizationToken and sts:GetServiceBearerToken permissions. For more information about
        authorization tokens, see CodeArtifact authentication and tokens. CodeArtifact authorization tokens are valid
        for a period of 12 hours when created with the login command. You can call login periodically to refresh the
        token. When you create an authorization token with the GetAuthorizationToken API, you can set a custom
        authorization period, up to a maximum of 12 hours, with the durationSeconds parameter. The authorization period
        begins after login or GetAuthorizationToken is called. If login or GetAuthorizationToken is called while
        assuming a role, the token lifetime is independent of the maximum session duration of the role. For example, if
        you call sts assume-role and specify a session duration of 15 minutes, then generate a CodeArtifact
        authorization token, the token will be valid for the full authorization period even though this is longer than
        the 15-minute session duration. See Using IAM Roles for more information on controlling session duration.

        Args:
            domain: The name of the domain that is in scope for the generated authorization token.
            domain_owner: The 12-digit account number of the Amazon Web Services account that owns the domain. It does
                not include dashes or spaces.
            duration: The time, in seconds, that the generated authorization token is valid. Valid values are 0 and any
                number between 900 (15 minutes) and 43200 (12 hours). A value of 0 will set the expiration of the
                authorization token to the same expiration of the user's role's temporary credentials.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/authorization-token"),
            query_params=[
                param[str]("domain", domain),
                param[str | None]("domain-owner", domain_owner),
                param[int | None]("duration", duration),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAuthorizationTokenResult],
            error_mapper=get_authorization_token_error_mapper,
            request_options=request_options,
        )
