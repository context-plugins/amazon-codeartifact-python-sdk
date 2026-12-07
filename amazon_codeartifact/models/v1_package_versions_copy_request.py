from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1PackageVersionsCopyRequest(SdkBaseModel):
    versions: Optional[list[str]] = UNSET
    """The versions of the package to be copied. You must specify versions or versionRevisions. You cannot specify
    both."""

    version_revisions: Optional[dict[str, str]] = Field(default=UNSET, alias="versionRevisions")
    """A list of key-value pairs. The keys are package versions and the values are package version revisions. A
    CopyPackageVersion operation succeeds if the specified versions in the source repository match the specified package
    version revision. You must specify versions or versionRevisions. You cannot specify both."""

    allow_overwrite: Optional[bool] = Field(default=UNSET, alias="allowOverwrite")
    """Set to true to overwrite a package version that already exists in the destination repository. If set to false and
    the package version already exists in the destination repository, the package version is returned in the
    failedVersions field of the response with an ALREADY_EXISTS error code."""

    include_from_upstream: Optional[bool] = Field(default=UNSET, alias="includeFromUpstream")
    """Set to true to copy packages from repositories that are upstream from the source repository to the destination
    repository. The default setting is false. For more information, see Working with upstream repositories."""


class V1PackageVersionsCopyRequestDict(TypedDict):
    versions: NotRequired[list[str]]
    version_revisions: NotRequired[dict[str, str]]
    allow_overwrite: NotRequired[bool]
    include_from_upstream: NotRequired[bool]
