from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_group_description import PackageGroupDescription, PackageGroupDescriptionDict


class DescribePackageGroupResult(SdkBaseModel):
    package_group: Optional[PackageGroupDescription] = Field(default=UNSET, alias="packageGroup")


class DescribePackageGroupResultDict(TypedDict):
    package_group: NotRequired[PackageGroupDescriptionDict]
