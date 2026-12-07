from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str
    """The tag key."""

    value: str
    """The tag value."""


class TagModelDict(TypedDict):
    key: str
    value: str
