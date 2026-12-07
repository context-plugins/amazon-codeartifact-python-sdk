from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssociationTypeGetAssociatedPackageGroupResult(str, Enum):
    """Describes the strength of the association between the package and package group. A strong match is also known as
    an exact match, and a weak match is known as a relative match."""

    STRONG = "STRONG"
    WEAK = "WEAK"

    __str__ = str.__str__


AssociationTypeGetAssociatedPackageGroupResultOrStr: TypeAlias = Annotated[
    AssociationTypeGetAssociatedPackageGroupResult | str,
    open_enum_validator(AssociationTypeGetAssociatedPackageGroupResult),
]
