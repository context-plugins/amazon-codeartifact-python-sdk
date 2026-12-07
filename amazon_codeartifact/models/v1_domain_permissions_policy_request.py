from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1DomainPermissionsPolicyRequest(SdkBaseModel):
    domain: str
    """The name of the domain on which to set the resource policy."""

    domain_owner: Optional[str] = Field(default=UNSET, alias="domainOwner")
    """The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes
    or spaces."""

    policy_revision: Optional[str] = Field(default=UNSET, alias="policyRevision")
    """The current revision of the resource policy to be set. This revision is used for optimistic locking, which
    prevents others from overwriting your changes to the domain's resource policy."""

    policy_document: str = Field(alias="policyDocument")
    """A valid displayable JSON Aspen policy string to be set as the access control resource policy on the provided
    domain."""


class V1DomainPermissionsPolicyRequestDict(TypedDict):
    domain: str
    domain_owner: NotRequired[str]
    policy_revision: NotRequired[str]
    policy_document: str
