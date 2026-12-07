from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class DomainDescription(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the domain."""

    owner: Optional[str] = UNSET
    """The Amazon Web Services account ID that owns the domain."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the domain."""

    status: Optional[StatusOrStr] = UNSET
    """The current status of a domain."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdTime")
    """A timestamp that represents the date and time the domain was created."""

    encryption_key: Optional[str] = Field(default=UNSET, alias="encryptionKey")
    """The ARN of an Key Management Service (KMS) key associated with a domain."""

    repository_count: Optional[int] = Field(default=UNSET, alias="repositoryCount")
    """The number of repositories in the domain."""

    asset_size_bytes: Optional[int] = Field(default=UNSET, alias="assetSizeBytes")
    """The total size of all assets in the domain."""

    s3_bucket_arn: Optional[str] = Field(default=UNSET, alias="s3BucketArn")
    """The Amazon Resource Name (ARN) of the Amazon S3 bucket that is used to store package assets in the domain."""


class DomainDescriptionDict(TypedDict):
    name: NotRequired[str]
    owner: NotRequired[str]
    arn: NotRequired[str]
    status: NotRequired[StatusOrStr]
    created_time: NotRequired[RFC3339DateTime]
    encryption_key: NotRequired[str]
    repository_count: NotRequired[int]
    asset_size_bytes: NotRequired[int]
    s3_bucket_arn: NotRequired[str]
