from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class ValidationExceptionError(SdkBaseModel):
    message: str
    reason: Optional[ReasonOrStr] = UNSET


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: NotRequired[ReasonOrStr]
