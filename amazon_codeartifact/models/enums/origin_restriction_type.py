from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OriginRestrictionType(str, Enum):
    """The origin configuration restriction type of the allowed repository."""

    EXTERNAL_UPSTREAM = "EXTERNAL_UPSTREAM"
    INTERNAL_UPSTREAM = "INTERNAL_UPSTREAM"
    PUBLISH = "PUBLISH"

    __str__ = str.__str__


OriginRestrictionTypeOrStr: TypeAlias = Annotated[
    OriginRestrictionType | str, open_enum_validator(OriginRestrictionType)
]
