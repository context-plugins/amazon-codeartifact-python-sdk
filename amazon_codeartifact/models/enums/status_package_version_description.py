from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPackageVersionDescription(str, Enum):
    """A string that contains the status of the package version."""

    PUBLISHED = "Published"
    UNFINISHED = "Unfinished"
    UNLISTED = "Unlisted"
    ARCHIVED = "Archived"
    DISPOSED = "Disposed"
    DELETED = "Deleted"

    __str__ = str.__str__


StatusPackageVersionDescriptionOrStr: TypeAlias = Annotated[
    StatusPackageVersionDescription | str, open_enum_validator(StatusPackageVersionDescription)
]
