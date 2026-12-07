from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.expected_status_v1_package_versions_update_status_request import (
    ExpectedStatusV1PackageVersionsUpdateStatusRequestOrStr,
)
from .enums.target_status import TargetStatusOrStr


class V1PackageVersionsUpdateStatusRequest(SdkBaseModel):
    versions: list[str]
    """An array of strings that specify the versions of the package with the statuses to update."""

    version_revisions: Optional[dict[str, str]] = Field(default=UNSET, alias="versionRevisions")
    """A map of package versions and package version revisions. The map key is the package version (for example, 3.5.2),
    and the map value is the package version revision."""

    expected_status: Optional[ExpectedStatusV1PackageVersionsUpdateStatusRequestOrStr] = Field(
        default=UNSET, alias="expectedStatus"
    )
    """The package version’s expected status before it is updated. If expectedStatus is provided, the package version's
    status is updated only if its status at the time UpdatePackageVersionsStatus is called matches expectedStatus."""

    target_status: TargetStatusOrStr = Field(alias="targetStatus")
    """The status you want to change the package version status to."""


class V1PackageVersionsUpdateStatusRequestDict(TypedDict):
    versions: list[str]
    version_revisions: NotRequired[dict[str, str]]
    expected_status: NotRequired[ExpectedStatusV1PackageVersionsUpdateStatusRequestOrStr]
    target_status: TargetStatusOrStr
