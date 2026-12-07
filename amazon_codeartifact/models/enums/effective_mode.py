from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EffectiveMode(str, Enum):
    """The effective package group origin restriction setting. If the value of mode is ALLOW,
    ALLOW_SPECIFIC_REPOSITORIES, or BLOCK, then the value of effectiveMode is the same. Otherwise, when the value of
    mode is INHERIT, then the value of effectiveMode is the value of mode of the first parent group which does not have
    a value of INHERIT."""

    ALLOW = "ALLOW"
    ALLOW_SPECIFIC_REPOSITORIES = "ALLOW_SPECIFIC_REPOSITORIES"
    BLOCK = "BLOCK"
    INHERIT = "INHERIT"

    __str__ = str.__str__


EffectiveModeOrStr: TypeAlias = Annotated[EffectiveMode | str, open_enum_validator(EffectiveMode)]
