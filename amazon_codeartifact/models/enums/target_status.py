from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetStatus(str, Enum):
    """The status you want to change the package version status to."""

    PUBLISHED = "Published"
    UNFINISHED = "Unfinished"
    UNLISTED = "Unlisted"
    ARCHIVED = "Archived"
    DISPOSED = "Disposed"
    DELETED = "Deleted"

    __str__ = str.__str__


TargetStatusOrStr: TypeAlias = Annotated[TargetStatus | str, open_enum_validator(TargetStatus)]
