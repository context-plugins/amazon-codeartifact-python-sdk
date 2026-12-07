from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OriginRestrictionTypeListAllowedRepositoriesForGroup(str, Enum):
    EXTERNAL_UPSTREAM = "EXTERNAL_UPSTREAM"
    INTERNAL_UPSTREAM = "INTERNAL_UPSTREAM"
    PUBLISH = "PUBLISH"

    __str__ = str.__str__


OriginRestrictionTypeListAllowedRepositoriesForGroupOrStr: TypeAlias = Annotated[
    OriginRestrictionTypeListAllowedRepositoriesForGroup | str,
    open_enum_validator(OriginRestrictionTypeListAllowedRepositoriesForGroup),
]
