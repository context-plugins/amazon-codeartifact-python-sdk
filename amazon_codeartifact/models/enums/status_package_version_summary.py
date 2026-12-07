from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPackageVersionSummary(str, Enum):
    """A string that contains the status of the package version. It can be one of the following:"""

    PUBLISHED = "Published"
    UNFINISHED = "Unfinished"
    UNLISTED = "Unlisted"
    ARCHIVED = "Archived"
    DISPOSED = "Disposed"
    DELETED = "Deleted"

    __str__ = str.__str__


StatusPackageVersionSummaryOrStr: TypeAlias = Annotated[
    StatusPackageVersionSummary | str, open_enum_validator(StatusPackageVersionSummary)
]
