from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAllowedRepositoriesForGroupResult(SdkBaseModel):
    allowed_repositories: Optional[list[str]] = Field(default=UNSET, alias="allowedRepositories")
    """The list of allowed repositories for the package group and origin configuration restriction type."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class ListAllowedRepositoriesForGroupResultDict(TypedDict):
    allowed_repositories: NotRequired[list[str]]
    next_token: NotRequired[str]
