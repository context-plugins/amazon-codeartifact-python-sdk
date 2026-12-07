from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_entry_point import DomainEntryPoint, DomainEntryPointDict
from .enums.origin_type import OriginTypeOrStr


class PackageVersionOrigin(SdkBaseModel):
    domain_entry_point: Optional[DomainEntryPoint] = Field(default=UNSET, alias="domainEntryPoint")
    origin_type: Optional[OriginTypeOrStr] = Field(default=UNSET, alias="originType")
    """Describes how the package version was originally added to the domain. An INTERNAL origin type means the package
    version was published directly to a repository in the domain. An EXTERNAL origin type means the package version was
    ingested from an external connection."""


class PackageVersionOriginDict(TypedDict):
    domain_entry_point: NotRequired[DomainEntryPointDict]
    origin_type: NotRequired[OriginTypeOrStr]
