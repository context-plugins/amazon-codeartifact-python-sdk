from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_description import RepositoryDescription, RepositoryDescriptionDict


class AssociateExternalConnectionResult(SdkBaseModel):
    repository: Optional[RepositoryDescription] = UNSET


class AssociateExternalConnectionResultDict(TypedDict):
    repository: NotRequired[RepositoryDescriptionDict]
