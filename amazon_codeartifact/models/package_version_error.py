from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class PackageVersionError(SdkBaseModel):
    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="errorCode")
    """The error code associated with the error. Valid error codes are: ALREADY_EXISTS MISMATCHED_REVISION
    MISMATCHED_STATUS NOT_ALLOWED NOT_FOUND SKIPPED"""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message associated with the error."""


class PackageVersionErrorDict(TypedDict):
    error_code: NotRequired[ErrorCodeOrStr]
    error_message: NotRequired[str]
