from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_group_summary import PackageGroupSummary, PackageGroupSummaryDict


class ListSubPackageGroupsResult(SdkBaseModel):
    package_groups: Optional[list[PackageGroupSummary]] = Field(default=UNSET, alias="packageGroups")
    """A list of sub package groups for the requested package group."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListSubPackageGroupsResultDict(TypedDict):
    package_groups: NotRequired[list[PackageGroupSummaryDict]]
    next_token: NotRequired[str]
