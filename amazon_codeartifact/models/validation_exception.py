from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class ValidationException(SdkBaseModel):
    message: str
    reason: Optional[ReasonOrStr] = UNSET


class ValidationExceptionDict(TypedDict):
    message: str
    reason: NotRequired[ReasonOrStr]
