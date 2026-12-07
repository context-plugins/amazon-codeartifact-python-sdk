from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .package_description import PackageDescription, PackageDescriptionDict


class DescribePackageResult(SdkBaseModel):
    package: PackageDescription


class DescribePackageResultDict(TypedDict):
    package: PackageDescriptionDict
