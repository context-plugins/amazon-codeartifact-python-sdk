from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_group_description import PackageGroupDescription, PackageGroupDescriptionDict


class UpdatePackageGroupOriginConfigurationResult(SdkBaseModel):
    package_group: Optional[PackageGroupDescription] = Field(default=UNSET, alias="packageGroup")
    allowed_repository_updates: Optional[dict[str, Any]] = Field(default=UNSET, alias="allowedRepositoryUpdates")
    """Information about the updated allowed repositories after processing the request."""


class UpdatePackageGroupOriginConfigurationResultDict(TypedDict):
    package_group: NotRequired[PackageGroupDescriptionDict]
    allowed_repository_updates: NotRequired[dict[str, Any]]
