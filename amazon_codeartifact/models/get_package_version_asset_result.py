from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetPackageVersionAssetResult(SdkBaseModel):
    asset: Optional[str] = UNSET
    """The binary file, or asset, that is downloaded."""

    asset_name: Optional[str] = Field(default=UNSET, alias="assetName")
    """The name of the asset that is downloaded."""

    package_version: Optional[str] = Field(default=UNSET, alias="packageVersion")
    """A string that contains the package version (for example, 3.5.2)."""

    package_version_revision: Optional[str] = Field(default=UNSET, alias="packageVersionRevision")
    """The name of the package version revision that contains the downloaded asset."""


class GetPackageVersionAssetResultDict(TypedDict):
    asset: NotRequired[str]
    asset_name: NotRequired[str]
    package_version: NotRequired[str]
    package_version_revision: NotRequired[str]
