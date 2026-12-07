from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OriginType(str, Enum):
    """Describes how the package version was originally added to the domain. An INTERNAL origin type means the package
    version was published directly to a repository in the domain. An EXTERNAL origin type means the package version was
    ingested from an external connection."""

    INTERNAL = "INTERNAL"
    EXTERNAL = "EXTERNAL"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


OriginTypeOrStr: TypeAlias = Annotated[OriginType | str, open_enum_validator(OriginType)]
