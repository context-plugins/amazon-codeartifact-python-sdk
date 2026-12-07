from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainEntryPoint(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository that a package was originally published to."""

    external_connection_name: Optional[str] = Field(default=UNSET, alias="externalConnectionName")
    """The name of the external connection that a package was ingested from."""


class DomainEntryPointDict(TypedDict):
    repository_name: NotRequired[str]
    external_connection_name: NotRequired[str]
