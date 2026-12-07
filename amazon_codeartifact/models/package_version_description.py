from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.format_variant_ruznjf import FormatVariantRuznjfOrStr
from .enums.status_package_version_description import StatusPackageVersionDescriptionOrStr
from .license_info import LicenseInfo, LicenseInfoDict
from .package_version_origin import PackageVersionOrigin, PackageVersionOriginDict


class PackageVersionDescription(SdkBaseModel):
    format: Optional[FormatVariantRuznjfOrStr] = UNSET
    """The format of the package version."""

    namespace: Optional[str] = UNSET
    """The namespace of the package version. The package component that specifies its namespace depends on its type. For
    example: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package version
    is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package versions
    do not contain a corresponding component, package versions of those formats do not have a namespace."""

    package_name: Optional[str] = Field(default=UNSET, alias="packageName")
    """The name of the requested package."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The name of the package that is displayed. The displayName varies depending on the package version's format. For
    example, if an npm package is named ui, is in the namespace vue, and has the format npm, then the displayName is
    @vue/ui."""

    version: Optional[str] = UNSET
    """The version of the package."""

    summary: Optional[str] = UNSET
    """A summary of the package version. The summary is extracted from the package. The information in and detail level
    of the summary depends on the package version's format."""

    home_page: Optional[str] = Field(default=UNSET, alias="homePage")
    """The homepage associated with the package."""

    source_code_repository: Optional[str] = Field(default=UNSET, alias="sourceCodeRepository")
    """The repository for the source code in the package version, or the source code used to build it."""

    published_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="publishedTime")
    """A timestamp that contains the date and time the package version was published."""

    licenses: Optional[list[LicenseInfo]] = UNSET
    """Information about licenses associated with the package version."""

    revision: Optional[str] = UNSET
    """The revision of the package version."""

    status: Optional[StatusPackageVersionDescriptionOrStr] = UNSET
    """A string that contains the status of the package version."""

    origin: Optional[PackageVersionOrigin] = UNSET


class PackageVersionDescriptionDict(TypedDict):
    format: NotRequired[FormatVariantRuznjfOrStr]
    namespace: NotRequired[str]
    package_name: NotRequired[str]
    display_name: NotRequired[str]
    version: NotRequired[str]
    summary: NotRequired[str]
    home_page: NotRequired[str]
    source_code_repository: NotRequired[str]
    published_time: NotRequired[RFC3339DateTime]
    licenses: NotRequired[list[LicenseInfoDict]]
    revision: NotRequired[str]
    status: NotRequired[StatusPackageVersionDescriptionOrStr]
    origin: NotRequired[PackageVersionOriginDict]
