from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .upstream_repository import UpstreamRepository, UpstreamRepositoryDict


class V1RepositoryRequestUpdateRepository(SdkBaseModel):
    description: Optional[str] = UNSET
    """An updated repository description."""

    upstreams: Optional[list[UpstreamRepository]] = UNSET
    """A list of upstream repositories to associate with the repository. The order of the upstream repositories in the
    list determines their priority order when CodeArtifact looks for a requested package version. For more information,
    see Working with upstream repositories."""


class V1RepositoryRequestUpdateRepositoryDict(TypedDict):
    description: NotRequired[str]
    upstreams: NotRequired[list[UpstreamRepositoryDict]]
