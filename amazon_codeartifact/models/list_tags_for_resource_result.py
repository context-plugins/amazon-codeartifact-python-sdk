from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceResult(SdkBaseModel):
    tags: Optional[list[TagModel]] = UNSET
    """A list of tag key and value pairs associated with the specified resource."""


class ListTagsForResourceResultDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
