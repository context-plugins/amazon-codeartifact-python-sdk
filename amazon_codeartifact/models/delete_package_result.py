from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_summary import PackageSummary, PackageSummaryDict


class DeletePackageResult(SdkBaseModel):
    deleted_package: Optional[PackageSummary] = Field(default=UNSET, alias="deletedPackage")


class DeletePackageResultDict(TypedDict):
    deleted_package: NotRequired[PackageSummaryDict]
