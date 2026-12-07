from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Publish(str, Enum):
    """The package origin configuration that determines if new versions of the package can be published directly to the
    repository."""

    ALLOW = "ALLOW"
    BLOCK = "BLOCK"

    __str__ = str.__str__


PublishOrStr: TypeAlias = Annotated[Publish | str, open_enum_validator(Publish)]
