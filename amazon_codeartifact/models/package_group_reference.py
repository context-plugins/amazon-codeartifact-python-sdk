from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PackageGroupReference(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the package group."""

    pattern: Optional[str] = UNSET
    """The pattern of the package group. The pattern determines which packages are associated with the package group,
    and is also the identifier of the package group."""


class PackageGroupReferenceDict(TypedDict):
    arn: NotRequired[str]
    pattern: NotRequired[str]
