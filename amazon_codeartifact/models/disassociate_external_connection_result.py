from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_description import RepositoryDescription, RepositoryDescriptionDict


class DisassociateExternalConnectionResult(SdkBaseModel):
    repository: Optional[RepositoryDescription] = UNSET


class DisassociateExternalConnectionResultDict(TypedDict):
    repository: NotRequired[RepositoryDescriptionDict]
