from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .repository_external_connection_info import RepositoryExternalConnectionInfo, RepositoryExternalConnectionInfoDict
from .upstream_repository_info import UpstreamRepositoryInfo, UpstreamRepositoryInfoDict


class RepositoryDescription(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the repository."""

    administrator_account: Optional[str] = Field(default=UNSET, alias="administratorAccount")
    """The 12-digit account number of the Amazon Web Services account that manages the repository."""

    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The name of the domain that contains the repository."""

    domain_owner: Optional[str] = Field(default=UNSET, alias="domainOwner")
    """The 12-digit account number of the Amazon Web Services account that owns the domain that contains the repository.
    It does not include dashes or spaces."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the repository."""

    description: Optional[str] = UNSET
    """A text description of the repository."""

    upstreams: Optional[list[UpstreamRepositoryInfo]] = UNSET
    """A list of upstream repositories to associate with the repository. The order of the upstream repositories in the
    list determines their priority order when CodeArtifact looks for a requested package version. For more information,
    see Working with upstream repositories."""

    external_connections: Optional[list[RepositoryExternalConnectionInfo]] = Field(
        default=UNSET, alias="externalConnections"
    )
    """An array of external connections associated with the repository."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdTime")
    """A timestamp that represents the date and time the repository was created."""


class RepositoryDescriptionDict(TypedDict):
    name: NotRequired[str]
    administrator_account: NotRequired[str]
    domain_name: NotRequired[str]
    domain_owner: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    upstreams: NotRequired[list[UpstreamRepositoryInfoDict]]
    external_connections: NotRequired[list[RepositoryExternalConnectionInfoDict]]
    created_time: NotRequired[RFC3339DateTime]
