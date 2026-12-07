from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetAuthorizationTokenResult(SdkBaseModel):
    authorization_token: Optional[str] = Field(default=UNSET, alias="authorizationToken")
    """The returned authentication token."""

    expiration: Optional[RFC3339DateTime] = UNSET
    """A timestamp that specifies the date and time the authorization token expires."""


class GetAuthorizationTokenResultDict(TypedDict):
    authorization_token: NotRequired[str]
    expiration: NotRequired[RFC3339DateTime]
