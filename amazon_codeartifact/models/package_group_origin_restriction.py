from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.effective_mode import EffectiveModeOrStr
from .enums.mode import ModeOrStr
from .package_group_reference import PackageGroupReference, PackageGroupReferenceDict


class PackageGroupOriginRestriction(SdkBaseModel):
    mode: Optional[ModeOrStr] = UNSET
    """The package group origin restriction setting. If the value of mode is ALLOW, ALLOW_SPECIFIC_REPOSITORIES, or
    BLOCK, then the value of effectiveMode is the same. Otherwise, when the value is INHERIT, then the value of
    effectiveMode is the value of mode of the first parent group which does not have a value of INHERIT."""

    effective_mode: Optional[EffectiveModeOrStr] = Field(default=UNSET, alias="effectiveMode")
    """The effective package group origin restriction setting. If the value of mode is ALLOW,
    ALLOW_SPECIFIC_REPOSITORIES, or BLOCK, then the value of effectiveMode is the same. Otherwise, when the value of
    mode is INHERIT, then the value of effectiveMode is the value of mode of the first parent group which does not have
    a value of INHERIT."""

    inherited_from: Optional[PackageGroupReference] = Field(default=UNSET, alias="inheritedFrom")
    repositories_count: Optional[int] = Field(default=UNSET, alias="repositoriesCount")
    """The number of repositories in the allowed repository list."""


class PackageGroupOriginRestrictionDict(TypedDict):
    mode: NotRequired[ModeOrStr]
    effective_mode: NotRequired[EffectiveModeOrStr]
    inherited_from: NotRequired[PackageGroupReferenceDict]
    repositories_count: NotRequired[int]
