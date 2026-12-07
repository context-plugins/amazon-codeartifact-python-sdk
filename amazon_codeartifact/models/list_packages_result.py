from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_summary import PackageSummary, PackageSummaryDict


class ListPackagesResult(SdkBaseModel):
    packages: Optional[list[PackageSummary]] = UNSET
    """The list of returned PackageSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListPackagesResultDict(TypedDict):
    packages: NotRequired[list[PackageSummaryDict]]
    next_token: NotRequired[str]
