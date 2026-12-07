from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRepositoryEndpointResult(SdkBaseModel):
    repository_endpoint: Optional[str] = Field(default=UNSET, alias="repositoryEndpoint")
    """A string that specifies the URL of the returned endpoint."""


class GetRepositoryEndpointResultDict(TypedDict):
    repository_endpoint: NotRequired[str]
