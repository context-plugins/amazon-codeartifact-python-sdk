from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .package_version_description import PackageVersionDescription, PackageVersionDescriptionDict


class DescribePackageVersionResult(SdkBaseModel):
    package_version: PackageVersionDescription = Field(alias="packageVersion")


class DescribePackageVersionResultDict(TypedDict):
    package_version: PackageVersionDescriptionDict
