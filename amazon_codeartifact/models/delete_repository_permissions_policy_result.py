from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_policy import ResourcePolicy, ResourcePolicyDict


class DeleteRepositoryPermissionsPolicyResult(SdkBaseModel):
    policy: Optional[ResourcePolicy] = UNSET


class DeleteRepositoryPermissionsPolicyResultDict(TypedDict):
    policy: NotRequired[ResourcePolicyDict]
