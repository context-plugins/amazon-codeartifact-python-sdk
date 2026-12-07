from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssetSummary(SdkBaseModel):
    name: str
    """The name of the asset."""

    size: Optional[int] = UNSET
    """The size of the asset."""

    hashes: Optional[dict[str, str]] = UNSET
    """The hashes of the asset."""


class AssetSummaryDict(TypedDict):
    name: str
    size: NotRequired[int]
    hashes: NotRequired[dict[str, str]]
