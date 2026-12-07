from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_group_origin_restriction import PackageGroupOriginRestriction, PackageGroupOriginRestrictionDict


class PackageGroupOriginConfiguration(SdkBaseModel):
    restrictions: Optional[dict[str, PackageGroupOriginRestriction]] = UNSET
    """The origin configuration settings that determine how package versions can enter repositories."""


class PackageGroupOriginConfigurationDict(TypedDict):
    restrictions: NotRequired[dict[str, PackageGroupOriginRestrictionDict]]
