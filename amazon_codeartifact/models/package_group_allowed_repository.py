from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.origin_restriction_type import OriginRestrictionTypeOrStr


class PackageGroupAllowedRepository(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the allowed repository."""

    origin_restriction_type: Optional[OriginRestrictionTypeOrStr] = Field(default=UNSET, alias="originRestrictionType")
    """The origin configuration restriction type of the allowed repository."""


class PackageGroupAllowedRepositoryDict(TypedDict):
    repository_name: NotRequired[str]
    origin_restriction_type: NotRequired[OriginRestrictionTypeOrStr]
