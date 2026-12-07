from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_domain_summary import StatusDomainSummaryOrStr


class DomainSummary(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the domain."""

    owner: Optional[str] = UNSET
    """The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes
    or spaces."""

    arn: Optional[str] = UNSET
    """The ARN of the domain."""

    status: Optional[StatusDomainSummaryOrStr] = UNSET
    """A string that contains the status of the domain."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdTime")
    """A timestamp that contains the date and time the domain was created."""

    encryption_key: Optional[str] = Field(default=UNSET, alias="encryptionKey")
    """The key used to encrypt the domain."""


class DomainSummaryDict(TypedDict):
    name: NotRequired[str]
    owner: NotRequired[str]
    arn: NotRequired[str]
    status: NotRequired[StatusDomainSummaryOrStr]
    created_time: NotRequired[RFC3339DateTime]
    encryption_key: NotRequired[str]
