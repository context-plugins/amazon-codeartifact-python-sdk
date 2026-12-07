from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourcePolicy(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the resource associated with the resource policy"""

    revision: Optional[str] = UNSET
    """The current revision of the resource policy."""

    document: Optional[str] = UNSET
    """The resource policy formatted in JSON."""


class ResourcePolicyDict(TypedDict):
    resource_arn: NotRequired[str]
    revision: NotRequired[str]
    document: NotRequired[str]
