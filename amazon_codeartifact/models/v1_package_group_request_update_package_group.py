from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1PackageGroupRequestUpdatePackageGroup(SdkBaseModel):
    package_group: str = Field(alias="packageGroup")
    """The pattern of the package group to be updated."""

    contact_info: Optional[str] = Field(default=UNSET, alias="contactInfo")
    """Contact information which you want to update the requested package group with."""

    description: Optional[str] = UNSET
    """The description you want to update the requested package group with."""


class V1PackageGroupRequestUpdatePackageGroupDict(TypedDict):
    package_group: str
    contact_info: NotRequired[str]
    description: NotRequired[str]
