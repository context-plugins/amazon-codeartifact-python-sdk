from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1UntagRequest(SdkBaseModel):
    tag_keys: list[str] = Field(alias="tagKeys")
    """The tag key for each tag that you want to remove from the resource."""


class V1UntagRequestDict(TypedDict):
    tag_keys: list[str]
