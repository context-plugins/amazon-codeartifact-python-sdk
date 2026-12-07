from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseInfo(SdkBaseModel):
    name: Optional[str] = UNSET
    """Name of the license."""

    url: Optional[str] = UNSET
    """The URL for license data."""


class LicenseInfoDict(TypedDict):
    name: NotRequired[str]
    url: NotRequired[str]
