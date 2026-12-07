from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .associated_package import AssociatedPackage, AssociatedPackageDict


class ListAssociatedPackagesResult(SdkBaseModel):
    packages: Optional[list[AssociatedPackage]] = UNSET
    """The list of packages associated with the requested package group."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class ListAssociatedPackagesResultDict(TypedDict):
    packages: NotRequired[list[AssociatedPackageDict]]
    next_token: NotRequired[str]
