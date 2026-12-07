from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OriginTypeListPackageVersions(str, Enum):
    INTERNAL = "INTERNAL"
    EXTERNAL = "EXTERNAL"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


OriginTypeListPackageVersionsOrStr: TypeAlias = Annotated[
    OriginTypeListPackageVersions | str, open_enum_validator(OriginTypeListPackageVersions)
]
