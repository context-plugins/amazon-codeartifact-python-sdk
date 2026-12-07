from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_version_error import PackageVersionError, PackageVersionErrorDict
from .successful_package_version_info import SuccessfulPackageVersionInfo, SuccessfulPackageVersionInfoDict


class UpdatePackageVersionsStatusResult(SdkBaseModel):
    successful_versions: Optional[dict[str, SuccessfulPackageVersionInfo]] = Field(
        default=UNSET, alias="successfulVersions"
    )
    """A list of PackageVersionError objects, one for each package version with a status that failed to update."""

    failed_versions: Optional[dict[str, PackageVersionError]] = Field(default=UNSET, alias="failedVersions")
    """A list of SuccessfulPackageVersionInfo objects, one for each package version with a status that successfully
    updated."""


class UpdatePackageVersionsStatusResultDict(TypedDict):
    successful_versions: NotRequired[dict[str, SuccessfulPackageVersionInfoDict]]
    failed_versions: NotRequired[dict[str, PackageVersionErrorDict]]
