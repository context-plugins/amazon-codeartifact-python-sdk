from __future__ import annotations

from typing import Any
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
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.v1_untag_request import V1UntagRequest, V1UntagRequestDict
from ..server.server import Server


class Untag:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UntagWithRawResponse(client, server, auth)

    def untag_resource(
        self,
        resource_arn: str,
        *,
        body: V1UntagRequest | V1UntagRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes tags from a resource in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_arn, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UntagWithRawResponse:
        return self._with_raw_response


class AsyncUntag:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUntagWithRawResponse(client, server, auth)

    async def untag_resource(
        self,
        resource_arn: str,
        *,
        body: V1UntagRequest | V1UntagRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes tags from a resource in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_arn, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUntagWithRawResponse:
        return self._with_raw_response


class UntagWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def untag_resource(
        self,
        resource_arn: str,
        *,
        body: V1UntagRequest | V1UntagRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes tags from a resource in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/untag"),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1UntagRequest | V1UntagRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncUntagWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def untag_resource(
        self,
        resource_arn: str,
        *,
        body: V1UntagRequest | V1UntagRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes tags from a resource in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/untag"),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1UntagRequest | V1UntagRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
