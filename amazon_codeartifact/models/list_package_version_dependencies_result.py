from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_list_package_version_dependencies_result import FormatListPackageVersionDependenciesResultOrStr
from .package_dependency import PackageDependency, PackageDependencyDict


class ListPackageVersionDependenciesResult(SdkBaseModel):
    format: Optional[FormatListPackageVersionDependenciesResultOrStr] = UNSET
    """A format that specifies the type of the package that contains the returned dependencies."""

    namespace: Optional[str] = UNSET
    """The namespace of the package version that contains the returned dependencies. The package component that
    specifies its namespace depends on its type. For example: The namespace is required when listing dependencies from
    package versions of the following formats: Maven The namespace of a Maven package version is its groupId. The
    namespace of an npm package version is its scope. Python and NuGet package versions do not contain a corresponding
    component, package versions of those formats do not have a namespace."""

    package: Optional[str] = UNSET
    """The name of the package that contains the returned package versions dependencies."""

    version: Optional[str] = UNSET
    """The version of the package that is specified in the request."""

    version_revision: Optional[str] = Field(default=UNSET, alias="versionRevision")
    """The current revision associated with the package version."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    dependencies: Optional[list[PackageDependency]] = UNSET
    """The returned list of PackageDependency objects."""


class ListPackageVersionDependenciesResultDict(TypedDict):
    format: NotRequired[FormatListPackageVersionDependenciesResultOrStr]
    namespace: NotRequired[str]
    package: NotRequired[str]
    version: NotRequired[str]
    version_revision: NotRequired[str]
    next_token: NotRequired[str]
    dependencies: NotRequired[list[PackageDependencyDict]]
