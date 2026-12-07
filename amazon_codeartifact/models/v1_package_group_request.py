from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class V1PackageGroupRequest(SdkBaseModel):
    package_group: str = Field(alias="packageGroup")
    """The pattern of the package group to create. The pattern is also the identifier of the package group."""

    contact_info: Optional[str] = Field(default=UNSET, alias="contactInfo")
    """The contact information for the created package group."""

    description: Optional[str] = UNSET
    """A description of the package group."""

    tags: Optional[list[TagModel]] = UNSET
    """One or more tag key-value pairs for the package group."""


class V1PackageGroupRequestDict(TypedDict):
    package_group: str
    contact_info: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
