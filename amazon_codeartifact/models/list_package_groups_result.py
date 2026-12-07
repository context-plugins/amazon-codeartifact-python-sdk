from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_group_summary import PackageGroupSummary, PackageGroupSummaryDict


class ListPackageGroupsResult(SdkBaseModel):
    package_groups: Optional[list[PackageGroupSummary]] = Field(default=UNSET, alias="packageGroups")
    """The list of package groups in the requested domain."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class ListPackageGroupsResultDict(TypedDict):
    package_groups: NotRequired[list[PackageGroupSummaryDict]]
    next_token: NotRequired[str]
