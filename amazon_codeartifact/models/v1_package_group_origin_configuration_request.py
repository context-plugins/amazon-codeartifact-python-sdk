from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.restrictions import RestrictionsOrStr
from .package_group_allowed_repository import PackageGroupAllowedRepository, PackageGroupAllowedRepositoryDict


class V1PackageGroupOriginConfigurationRequest(SdkBaseModel):
    restrictions: Optional[dict[str, RestrictionsOrStr]] = UNSET
    """The origin configuration settings that determine how package versions can enter repositories."""

    add_allowed_repositories: Optional[list[PackageGroupAllowedRepository]] = Field(
        default=UNSET, alias="addAllowedRepositories"
    )
    """The repository name and restrictions to add to the allowed repository list of the specified package group."""

    remove_allowed_repositories: Optional[list[PackageGroupAllowedRepository]] = Field(
        default=UNSET, alias="removeAllowedRepositories"
    )
    """The repository name and restrictions to remove from the allowed repository list of the specified package
    group."""


class V1PackageGroupOriginConfigurationRequestDict(TypedDict):
    restrictions: NotRequired[dict[str, RestrictionsOrStr]]
    add_allowed_repositories: NotRequired[list[PackageGroupAllowedRepositoryDict]]
    remove_allowed_repositories: NotRequired[list[PackageGroupAllowedRepositoryDict]]
