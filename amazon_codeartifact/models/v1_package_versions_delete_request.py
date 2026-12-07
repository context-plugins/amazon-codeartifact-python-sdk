from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.expected_status import ExpectedStatusOrStr


class V1PackageVersionsDeleteRequest(SdkBaseModel):
    versions: list[str]
    """An array of strings that specify the versions of the package to delete."""

    expected_status: Optional[ExpectedStatusOrStr] = Field(default=UNSET, alias="expectedStatus")
    """The expected status of the package version to delete."""


class V1PackageVersionsDeleteRequestDict(TypedDict):
    versions: list[str]
    expected_status: NotRequired[ExpectedStatusOrStr]
