from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InternalServerExceptionError(SdkBaseModel):
    message: str


class InternalServerExceptionErrorDict(TypedDict):
    message: str
