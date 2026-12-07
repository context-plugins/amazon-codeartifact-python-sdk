from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_description import DomainDescription, DomainDescriptionDict


class DeleteDomainResult(SdkBaseModel):
    domain: Optional[DomainDescription] = UNSET


class DeleteDomainResultDict(TypedDict):
    domain: NotRequired[DomainDescriptionDict]
