from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_summary import RepositorySummary, RepositorySummaryDict


class ListRepositoriesInDomainResult(SdkBaseModel):
    repositories: Optional[list[RepositorySummary]] = UNSET
    """The returned list of repositories."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListRepositoriesInDomainResultDict(TypedDict):
    repositories: NotRequired[list[RepositorySummaryDict]]
    next_token: NotRequired[str]
