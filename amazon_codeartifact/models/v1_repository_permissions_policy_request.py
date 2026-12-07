from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1RepositoryPermissionsPolicyRequest(SdkBaseModel):
    policy_revision: Optional[str] = Field(default=UNSET, alias="policyRevision")
    """Sets the revision of the resource policy that specifies permissions to access the repository. This revision is
    used for optimistic locking, which prevents others from overwriting your changes to the repository's resource
    policy."""

    policy_document: str = Field(alias="policyDocument")
    """A valid displayable JSON Aspen policy string to be set as the access control resource policy on the provided
    repository."""


class V1RepositoryPermissionsPolicyRequestDict(TypedDict):
    policy_revision: NotRequired[str]
    policy_document: str
