from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class V1DomainRequest(SdkBaseModel):
    encryption_key: Optional[str] = Field(default=UNSET, alias="encryptionKey")
    """The encryption key for the domain. This is used to encrypt content stored in a domain. An encryption key can be a
    key ID, a key Amazon Resource Name (ARN), a key alias, or a key alias ARN. To specify an encryptionKey, your IAM
    role must have kms:DescribeKey and kms:CreateGrant permissions on the encryption key that is used. For more
    information, see DescribeKey in the Key Management Service API Reference and Key Management Service API Permissions
    Reference in the Key Management Service Developer Guide. CodeArtifact supports only symmetric CMKs. Do not associate
    an asymmetric CMK with your doma"""

    tags: Optional[list[TagModel]] = UNSET
    """One or more tag key-value pairs for the domain."""


class V1DomainRequestDict(TypedDict):
    encryption_key: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
