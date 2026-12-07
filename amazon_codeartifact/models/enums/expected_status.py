from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpectedStatus(str, Enum):
    """The expected status of the package version to delete."""

    PUBLISHED = "Published"
    UNFINISHED = "Unfinished"
    UNLISTED = "Unlisted"
    ARCHIVED = "Archived"
    DISPOSED = "Disposed"
    DELETED = "Deleted"

    __str__ = str.__str__


ExpectedStatusOrStr: TypeAlias = Annotated[ExpectedStatus | str, open_enum_validator(ExpectedStatus)]
