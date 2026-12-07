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
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource2_error import TagResource2ErrorBody, tag_resource2_error_mapper
from ..models.list_tags_for_resource_result import ListTagsForResourceResult
from ..models.v1_tag_request import V1TagRequest, V1TagRequestDict
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResult:
        """Gets information about Amazon Web Services tags for a specified Amazon Resource Name (ARN) in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to get tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options))

    def tag_resource2(
        self,
        resource_arn: str,
        *,
        body: V1TagRequest | V1TagRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds or updates tags for a resource in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to add or update tags for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource2(resource_arn, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResult:
        """Gets information about Amazon Web Services tags for a specified Amazon Resource Name (ARN) in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to get tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options)
        )

    async def tag_resource2(
        self,
        resource_arn: str,
        *,
        body: V1TagRequest | V1TagRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds or updates tags for a resource in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to add or update tags for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource2(resource_arn, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceResult, ListTagsForResourceErrorBody]:
        """Gets information about Amazon Web Services tags for a specified Amazon Resource Name (ARN) in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to get tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/tags"),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceResult],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource2(
        self,
        resource_arn: str,
        *,
        body: V1TagRequest | V1TagRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource2ErrorBody]:
        """Adds or updates tags for a resource in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to add or update tags for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/tag"),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1TagRequest | V1TagRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource2_error_mapper,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceResult, ListTagsForResourceErrorBody]:
        """Gets information about Amazon Web Services tags for a specified Amazon Resource Name (ARN) in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to get tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/tags"),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceResult],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource2(
        self,
        resource_arn: str,
        *,
        body: V1TagRequest | V1TagRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource2ErrorBody]:
        """Adds or updates tags for a resource in CodeArtifact.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to add or update tags for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/tag"),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1TagRequest | V1TagRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource2_error_mapper,
            request_options=request_options,
        )
