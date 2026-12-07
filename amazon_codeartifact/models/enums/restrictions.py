from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Restrictions(str, Enum):
    ALLOW = "ALLOW"
    ALLOW_SPECIFIC_REPOSITORIES = "ALLOW_SPECIFIC_REPOSITORIES"
    BLOCK = "BLOCK"
    INHERIT = "INHERIT"

    __str__ = str.__str__


RestrictionsOrStr: TypeAlias = Annotated[Restrictions | str, open_enum_validator(Restrictions)]
