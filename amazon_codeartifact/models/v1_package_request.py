from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .package_origin_restrictions import PackageOriginRestrictions, PackageOriginRestrictionsDict


class V1PackageRequest(SdkBaseModel):
    restrictions: PackageOriginRestrictions


class V1PackageRequestDict(TypedDict):
    restrictions: PackageOriginRestrictionsDict
