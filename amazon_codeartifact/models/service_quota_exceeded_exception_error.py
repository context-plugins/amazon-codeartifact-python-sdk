from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the resource."""

    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of Amazon Web Services resource."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeOrStr]
