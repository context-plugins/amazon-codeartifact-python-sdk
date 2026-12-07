from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_origin_restrictions import PackageOriginRestrictions, PackageOriginRestrictionsDict


class PackageOriginConfiguration(SdkBaseModel):
    restrictions: Optional[PackageOriginRestrictions] = UNSET


class PackageOriginConfigurationDict(TypedDict):
    restrictions: NotRequired[PackageOriginRestrictionsDict]
