from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_package_description import FormatPackageDescriptionOrStr
from .package_origin_configuration import PackageOriginConfiguration, PackageOriginConfigurationDict


class PackageDescription(SdkBaseModel):
    format: Optional[FormatPackageDescriptionOrStr] = UNSET
    """A format that specifies the type of the package."""

    namespace: Optional[str] = UNSET
    """The namespace of the package. The package component that specifies its namespace depends on its type. For
    example: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version
    is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions
    do not contain a corresponding component, package versions of those formats do not have a namespace."""

    name: Optional[str] = UNSET
    """The name of the package."""

    origin_configuration: Optional[PackageOriginConfiguration] = Field(default=UNSET, alias="originConfiguration")


class PackageDescriptionDict(TypedDict):
    format: NotRequired[FormatPackageDescriptionOrStr]
    namespace: NotRequired[str]
    name: NotRequired[str]
    origin_configuration: NotRequired[PackageOriginConfigurationDict]
