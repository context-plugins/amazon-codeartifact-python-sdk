from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .upstream_repository import UpstreamRepository, UpstreamRepositoryDict


class V1RepositoryRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the created repository."""

    upstreams: Optional[list[UpstreamRepository]] = UNSET
    """A list of upstream repositories to associate with the repository. The order of the upstream repositories in the
    list determines their priority order when CodeArtifact looks for a requested package version. For more information,
    see Working with upstream repositories."""

    tags: Optional[list[TagModel]] = UNSET
    """One or more tag key-value pairs for the repository."""


class V1RepositoryRequestDict(TypedDict):
    description: NotRequired[str]
    upstreams: NotRequired[list[UpstreamRepositoryDict]]
    tags: NotRequired[list[TagModelDict]]
