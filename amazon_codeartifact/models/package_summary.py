from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_code_artifact_package_api import FormatCodeArtifactPackageApiOrStr
from .package_origin_configuration import PackageOriginConfiguration, PackageOriginConfigurationDict


class PackageSummary(SdkBaseModel):
    format: Optional[FormatCodeArtifactPackageApiOrStr] = UNSET
    """The format of the package."""

    namespace: Optional[str] = UNSET
    """The namespace of the package. The package component that specifies its namespace depends on its type. For
    example: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version
    is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions
    do not contain a corresponding component, package versions of those formats do not have a namespace."""

    package: Optional[str] = UNSET
    """The name of the package."""

    origin_configuration: Optional[PackageOriginConfiguration] = Field(default=UNSET, alias="originConfiguration")


class PackageSummaryDict(TypedDict):
    format: NotRequired[FormatCodeArtifactPackageApiOrStr]
    namespace: NotRequired[str]
    package: NotRequired[str]
    origin_configuration: NotRequired[PackageOriginConfigurationDict]
