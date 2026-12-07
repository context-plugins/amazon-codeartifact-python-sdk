from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpectedStatusV1PackageVersionsDisposeRequest(str, Enum):
    """The expected status of the package version to dispose."""

    PUBLISHED = "Published"
    UNFINISHED = "Unfinished"
    UNLISTED = "Unlisted"
    ARCHIVED = "Archived"
    DISPOSED = "Disposed"
    DELETED = "Deleted"

    __str__ = str.__str__


ExpectedStatusV1PackageVersionsDisposeRequestOrStr: TypeAlias = Annotated[
    ExpectedStatusV1PackageVersionsDisposeRequest | str,
    open_enum_validator(ExpectedStatusV1PackageVersionsDisposeRequest),
]
