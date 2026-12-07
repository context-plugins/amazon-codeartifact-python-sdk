from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RepositorySummary(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the repository."""

    administrator_account: Optional[str] = Field(default=UNSET, alias="administratorAccount")
    """The Amazon Web Services account ID that manages the repository."""

    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The name of the domain that contains the repository."""

    domain_owner: Optional[str] = Field(default=UNSET, alias="domainOwner")
    """The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes
    or spaces."""

    arn: Optional[str] = UNSET
    """The ARN of the repository."""

    description: Optional[str] = UNSET
    """The description of the repository."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdTime")
    """A timestamp that represents the date and time the repository was created."""


class RepositorySummaryDict(TypedDict):
    name: NotRequired[str]
    administrator_account: NotRequired[str]
    domain_name: NotRequired[str]
    domain_owner: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    created_time: NotRequired[RFC3339DateTime]
