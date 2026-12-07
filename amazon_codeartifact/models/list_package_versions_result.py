from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_list_package_versions_result import FormatListPackageVersionsResultOrStr
from .package_version_summary import PackageVersionSummary, PackageVersionSummaryDict


class ListPackageVersionsResult(SdkBaseModel):
    default_display_version: Optional[str] = Field(default=UNSET, alias="defaultDisplayVersion")
    """The default package version to display. This depends on the package format: For Maven and PyPI packages, it's the
    most recently published package version. For npm packages, it's the version referenced by the latest tag. If the
    latest tag is not set, it's the most recently published package version."""

    format: Optional[FormatListPackageVersionsResultOrStr] = UNSET
    """A format of the package."""

    namespace: Optional[str] = UNSET
    """The namespace of the package that contains the requested package versions. The package component that specifies
    its namespace depends on its type. For example: The namespace of a Maven package version is its groupId. The
    namespace of an npm or Swift package version is its scope. The namespace of a generic package is its namespace.
    Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those
    formats do not have a namespace."""

    package: Optional[str] = UNSET
    """The name of the package."""

    versions: Optional[list[PackageVersionSummary]] = UNSET
    """The returned list of PackageVersionSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListPackageVersionsResultDict(TypedDict):
    default_display_version: NotRequired[str]
    format: NotRequired[FormatListPackageVersionsResultOrStr]
    namespace: NotRequired[str]
    package: NotRequired[str]
    versions: NotRequired[list[PackageVersionSummaryDict]]
    next_token: NotRequired[str]
