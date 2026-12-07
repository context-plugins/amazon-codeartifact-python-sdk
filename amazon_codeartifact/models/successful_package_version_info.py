from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code_artifact_package_api import StatusCodeArtifactPackageApiOrStr


class SuccessfulPackageVersionInfo(SdkBaseModel):
    revision: Optional[str] = UNSET
    """The revision of a package version."""

    status: Optional[StatusCodeArtifactPackageApiOrStr] = UNSET
    """The status of a package version."""


class SuccessfulPackageVersionInfoDict(TypedDict):
    revision: NotRequired[str]
    status: NotRequired[StatusCodeArtifactPackageApiOrStr]
