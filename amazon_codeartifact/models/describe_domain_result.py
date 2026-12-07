from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_description import DomainDescription, DomainDescriptionDict


class DescribeDomainResult(SdkBaseModel):
    domain: Optional[DomainDescription] = UNSET


class DescribeDomainResultDict(TypedDict):
    domain: NotRequired[DomainDescriptionDict]
