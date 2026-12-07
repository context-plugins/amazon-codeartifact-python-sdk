from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingException(SdkBaseModel):
    message: str
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The time period, in seconds, to wait before retrying the request."""


class ThrottlingExceptionDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
