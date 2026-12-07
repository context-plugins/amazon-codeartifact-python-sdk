from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_summary import AssetSummary, AssetSummaryDict
from .enums.format_list_package_version_assets_result import FormatListPackageVersionAssetsResultOrStr


class ListPackageVersionAssetsResult(SdkBaseModel):
    format: Optional[FormatListPackageVersionAssetsResultOrStr] = UNSET
    """The format of the package that contains the requested package version assets."""

    namespace: Optional[str] = UNSET
    """The namespace of the package version that contains the requested package version assets. The package component
    that specifies its namespace depends on its type. For example: The namespace of a Maven package version is its
    groupId. The namespace of an npm or Swift package version is its scope. The namespace of a generic package is its
    namespace. Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package
    versions of those formats do not have a namespace."""

    package: Optional[str] = UNSET
    """The name of the package that contains the requested package version assets."""

    version: Optional[str] = UNSET
    """The version of the package associated with the requested assets."""

    version_revision: Optional[str] = Field(default=UNSET, alias="versionRevision")
    """The current revision associated with the package version."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are additional results, this is the token for the next set of results."""

    assets: Optional[list[AssetSummary]] = UNSET
    """The returned list of AssetSummary objects."""


class ListPackageVersionAssetsResultDict(TypedDict):
    format: NotRequired[FormatListPackageVersionAssetsResultOrStr]
    namespace: NotRequired[str]
    package: NotRequired[str]
    version: NotRequired[str]
    version_revision: NotRequired[str]
    next_token: NotRequired[str]
    assets: NotRequired[list[AssetSummaryDict]]
