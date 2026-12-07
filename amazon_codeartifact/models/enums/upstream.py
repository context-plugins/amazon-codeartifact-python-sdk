from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Upstream(str, Enum):
    """The package origin configuration that determines if new versions of the package can be added to the repository
    from an external connection or upstream source."""

    ALLOW = "ALLOW"
    BLOCK = "BLOCK"

    __str__ = str.__str__


UpstreamOrStr: TypeAlias = Annotated[Upstream | str, open_enum_validator(Upstream)]
