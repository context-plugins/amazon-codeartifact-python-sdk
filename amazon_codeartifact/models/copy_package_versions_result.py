from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_version_error import PackageVersionError, PackageVersionErrorDict
from .successful_package_version_info import SuccessfulPackageVersionInfo, SuccessfulPackageVersionInfoDict


class CopyPackageVersionsResult(SdkBaseModel):
    successful_versions: Optional[dict[str, SuccessfulPackageVersionInfo]] = Field(
        default=UNSET, alias="successfulVersions"
    )
    """A list of the package versions that were successfully copied to your repository."""

    failed_versions: Optional[dict[str, PackageVersionError]] = Field(default=UNSET, alias="failedVersions")
    """A map of package versions that failed to copy and their error codes. The possible error codes are in the
    PackageVersionError data type. They are: ALREADY_EXISTS MISMATCHED_REVISION MISMATCHED_STATUS NOT_ALLOWED NOT_FOUND
    SKIPPED"""


class CopyPackageVersionsResultDict(TypedDict):
    successful_versions: NotRequired[dict[str, SuccessfulPackageVersionInfoDict]]
    failed_versions: NotRequired[dict[str, PackageVersionErrorDict]]
