from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_summary import AssetSummary, AssetSummaryDict
from .enums.format_variant_ruznjf import FormatVariantRuznjfOrStr
from .enums.status_publish_package_version_result import StatusPublishPackageVersionResultOrStr


class PublishPackageVersionResult(SdkBaseModel):
    format: Optional[FormatVariantRuznjfOrStr] = UNSET
    """The format of the package version."""

    namespace: Optional[str] = UNSET
    """The namespace of the package version."""

    package: Optional[str] = UNSET
    """The name of the package."""

    version: Optional[str] = UNSET
    """The version of the package."""

    version_revision: Optional[str] = Field(default=UNSET, alias="versionRevision")
    """The revision of the package version."""

    status: Optional[StatusPublishPackageVersionResultOrStr] = UNSET
    """A string that contains the status of the package version. For more information, see Package version status in the
    CodeArtifact User Guide."""

    asset: Optional[AssetSummary] = UNSET


class PublishPackageVersionResultDict(TypedDict):
    format: NotRequired[FormatVariantRuznjfOrStr]
    namespace: NotRequired[str]
    package: NotRequired[str]
    version: NotRequired[str]
    version_revision: NotRequired[str]
    status: NotRequired[StatusPublishPackageVersionResultOrStr]
    asset: NotRequired[AssetSummaryDict]
