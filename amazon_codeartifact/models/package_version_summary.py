from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_package_version_summary import StatusPackageVersionSummaryOrStr
from .package_version_origin import PackageVersionOrigin, PackageVersionOriginDict


class PackageVersionSummary(SdkBaseModel):
    version: str
    """Information about a package version."""

    revision: Optional[str] = UNSET
    """The revision associated with a package version."""

    status: StatusPackageVersionSummaryOrStr
    """A string that contains the status of the package version. It can be one of the following:"""

    origin: Optional[PackageVersionOrigin] = UNSET


class PackageVersionSummaryDict(TypedDict):
    version: str
    revision: NotRequired[str]
    status: StatusPackageVersionSummaryOrStr
    origin: NotRequired[PackageVersionOriginDict]
