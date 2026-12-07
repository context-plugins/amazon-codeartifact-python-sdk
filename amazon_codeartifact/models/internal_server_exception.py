from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InternalServerException(SdkBaseModel):
    message: str


class InternalServerExceptionDict(TypedDict):
    message: str
