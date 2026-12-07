from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.publish import PublishOrStr
from .enums.upstream import UpstreamOrStr


class PackageOriginRestrictions(SdkBaseModel):
    publish: PublishOrStr
    """The package origin configuration that determines if new versions of the package can be published directly to the
    repository."""

    upstream: UpstreamOrStr
    """The package origin configuration that determines if new versions of the package can be added to the repository
    from an external connection or upstream source."""


class PackageOriginRestrictionsDict(TypedDict):
    publish: PublishOrStr
    upstream: UpstreamOrStr
