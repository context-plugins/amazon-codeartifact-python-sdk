from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.expected_status_v1_package_versions_dispose_request import (
    ExpectedStatusV1PackageVersionsDisposeRequestOrStr,
)


class V1PackageVersionsDisposeRequest(SdkBaseModel):
    versions: list[str]
    """The versions of the package you want to dispose."""

    version_revisions: Optional[dict[str, str]] = Field(default=UNSET, alias="versionRevisions")
    """The revisions of the package versions you want to dispose."""

    expected_status: Optional[ExpectedStatusV1PackageVersionsDisposeRequestOrStr] = Field(
        default=UNSET, alias="expectedStatus"
    )
    """The expected status of the package version to dispose."""


class V1PackageVersionsDisposeRequestDict(TypedDict):
    versions: list[str]
    version_revisions: NotRequired[dict[str, str]]
    expected_status: NotRequired[ExpectedStatusV1PackageVersionsDisposeRequestOrStr]
