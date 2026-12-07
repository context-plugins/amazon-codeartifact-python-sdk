from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpstreamRepositoryInfo(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of an upstream repository."""


class UpstreamRepositoryInfoDict(TypedDict):
    repository_name: NotRequired[str]
