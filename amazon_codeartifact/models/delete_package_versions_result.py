from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_version_error import PackageVersionError, PackageVersionErrorDict
from .successful_package_version_info import SuccessfulPackageVersionInfo, SuccessfulPackageVersionInfoDict


class DeletePackageVersionsResult(SdkBaseModel):
    successful_versions: Optional[dict[str, SuccessfulPackageVersionInfo]] = Field(
        default=UNSET, alias="successfulVersions"
    )
    """A list of the package versions that were successfully deleted. The status of every successful version will be
    Deleted."""

    failed_versions: Optional[dict[str, PackageVersionError]] = Field(default=UNSET, alias="failedVersions")
    """A PackageVersionError object that contains a map of errors codes for the deleted package that failed. The
    possible error codes are: ALREADY_EXISTS MISMATCHED_REVISION MISMATCHED_STATUS NOT_ALLOWED NOT_FOUND SKIPPED"""


class DeletePackageVersionsResultDict(TypedDict):
    successful_versions: NotRequired[dict[str, SuccessfulPackageVersionInfoDict]]
    failed_versions: NotRequired[dict[str, PackageVersionErrorDict]]
