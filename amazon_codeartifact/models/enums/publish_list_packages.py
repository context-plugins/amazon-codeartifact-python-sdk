from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublishListPackages(str, Enum):
    ALLOW = "ALLOW"
    BLOCK = "BLOCK"

    __str__ = str.__str__


PublishListPackagesOrStr: TypeAlias = Annotated[PublishListPackages | str, open_enum_validator(PublishListPackages)]
