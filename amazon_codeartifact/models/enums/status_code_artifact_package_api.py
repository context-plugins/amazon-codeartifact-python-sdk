from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeArtifactPackageApi(str, Enum):
    """The status of a package version."""

    PUBLISHED = "Published"
    UNFINISHED = "Unfinished"
    UNLISTED = "Unlisted"
    ARCHIVED = "Archived"
    DISPOSED = "Disposed"
    DELETED = "Deleted"

    __str__ = str.__str__


StatusCodeArtifactPackageApiOrStr: TypeAlias = Annotated[
    StatusCodeArtifactPackageApi | str, open_enum_validator(StatusCodeArtifactPackageApi)
]
