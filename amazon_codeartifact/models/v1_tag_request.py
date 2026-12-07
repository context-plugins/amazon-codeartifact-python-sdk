from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class V1TagRequest(SdkBaseModel):
    tags: list[TagModel]
    """The tags you want to modify or add to the resource."""


class V1TagRequestDict(TypedDict):
    tags: list[TagModelDict]
