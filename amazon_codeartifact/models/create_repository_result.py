from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_description import RepositoryDescription, RepositoryDescriptionDict


class CreateRepositoryResult(SdkBaseModel):
    repository: Optional[RepositoryDescription] = UNSET


class CreateRepositoryResultDict(TypedDict):
    repository: NotRequired[RepositoryDescriptionDict]
