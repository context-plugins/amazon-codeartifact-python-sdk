from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_description import RepositoryDescription, RepositoryDescriptionDict


class DeleteRepositoryResult(SdkBaseModel):
    repository: Optional[RepositoryDescription] = UNSET


class DeleteRepositoryResultDict(TypedDict):
    repository: NotRequired[RepositoryDescriptionDict]
