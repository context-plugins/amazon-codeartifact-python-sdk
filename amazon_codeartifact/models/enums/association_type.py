from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssociationType(str, Enum):
    """Describes the strength of the association between the package and package group. A strong match can be thought of
    as an exact match, and a weak match can be thought of as a variation match, for example, the package name matches a
    variation of the package group pattern. For more information about package group pattern matching, including strong
    and weak matches, see Package group definition syntax and matching behavior in the CodeArtifact User Guide."""

    STRONG = "STRONG"
    WEAK = "WEAK"

    __str__ = str.__str__


AssociationTypeOrStr: TypeAlias = Annotated[AssociationType | str, open_enum_validator(AssociationType)]
