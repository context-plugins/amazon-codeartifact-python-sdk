from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_get_package_version_readme_result import FormatGetPackageVersionReadmeResultOrStr


class GetPackageVersionReadmeResult(SdkBaseModel):
    format: Optional[FormatGetPackageVersionReadmeResultOrStr] = UNSET
    """The format of the package with the requested readme file."""

    namespace: Optional[str] = UNSET
    """The namespace of the package version with the requested readme file. The package component that specifies its
    namespace depends on its type. For example: The namespace of a Maven package version is its groupId. The namespace
    of an npm or Swift package version is its scope. The namespace of a generic package is its namespace. Python, NuGet,
    Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not
    have a namespace."""

    package: Optional[str] = UNSET
    """The name of the package that contains the returned readme file."""

    version: Optional[str] = UNSET
    """The version of the package with the requested readme file."""

    version_revision: Optional[str] = Field(default=UNSET, alias="versionRevision")
    """The current revision associated with the package version."""

    readme: Optional[str] = UNSET
    """The text of the returned readme file."""


class GetPackageVersionReadmeResultDict(TypedDict):
    format: NotRequired[FormatGetPackageVersionReadmeResultOrStr]
    namespace: NotRequired[str]
    package: NotRequired[str]
    version: NotRequired[str]
    version_revision: NotRequired[str]
    readme: NotRequired[str]
