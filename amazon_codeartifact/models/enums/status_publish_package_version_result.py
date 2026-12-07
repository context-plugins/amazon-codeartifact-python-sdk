from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPublishPackageVersionResult(str, Enum):
    """A string that contains the status of the package version. For more information, see Package version status in the
    CodeArtifact User Guide."""

    PUBLISHED = "Published"
    UNFINISHED = "Unfinished"
    UNLISTED = "Unlisted"
    ARCHIVED = "Archived"
    DISPOSED = "Disposed"
    DELETED = "Deleted"

    __str__ = str.__str__


StatusPublishPackageVersionResultOrStr: TypeAlias = Annotated[
    StatusPublishPackageVersionResult | str, open_enum_validator(StatusPublishPackageVersionResult)
]
