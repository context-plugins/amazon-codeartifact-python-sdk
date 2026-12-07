from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpstreamListPackages(str, Enum):
    ALLOW = "ALLOW"
    BLOCK = "BLOCK"

    __str__ = str.__str__


UpstreamListPackagesOrStr: TypeAlias = Annotated[UpstreamListPackages | str, open_enum_validator(UpstreamListPackages)]
