from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpectedStatusV1PackageVersionsUpdateStatusRequest(str, Enum):
    """The package version’s expected status before it is updated. If expectedStatus is provided, the package version's
    status is updated only if its status at the time UpdatePackageVersionsStatus is called matches expectedStatus."""

    PUBLISHED = "Published"
    UNFINISHED = "Unfinished"
    UNLISTED = "Unlisted"
    ARCHIVED = "Archived"
    DISPOSED = "Disposed"
    DELETED = "Deleted"

    __str__ = str.__str__


ExpectedStatusV1PackageVersionsUpdateStatusRequestOrStr: TypeAlias = Annotated[
    ExpectedStatusV1PackageVersionsUpdateStatusRequest | str,
    open_enum_validator(ExpectedStatusV1PackageVersionsUpdateStatusRequest),
]
