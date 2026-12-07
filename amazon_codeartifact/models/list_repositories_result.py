from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_summary import RepositorySummary, RepositorySummaryDict


class ListRepositoriesResult(SdkBaseModel):
    repositories: Optional[list[RepositorySummary]] = UNSET
    """The returned list of RepositorySummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListRepositoriesResultDict(TypedDict):
    repositories: NotRequired[list[RepositorySummaryDict]]
    next_token: NotRequired[str]
