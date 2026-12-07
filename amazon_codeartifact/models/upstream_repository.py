from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpstreamRepository(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of an upstream repository."""


class UpstreamRepositoryDict(TypedDict):
    repository_name: str
