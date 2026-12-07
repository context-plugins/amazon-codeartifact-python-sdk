from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_summary import DomainSummary, DomainSummaryDict


class ListDomainsResult(SdkBaseModel):
    domains: Optional[list[DomainSummary]] = UNSET
    """The returned list of DomainSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class ListDomainsResultDict(TypedDict):
    domains: NotRequired[list[DomainSummaryDict]]
    next_token: NotRequired[str]
