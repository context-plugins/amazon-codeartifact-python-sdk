from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDomainSummary(str, Enum):
    """A string that contains the status of the domain."""

    ACTIVE = "Active"
    DELETED = "Deleted"

    __str__ = str.__str__


StatusDomainSummaryOrStr: TypeAlias = Annotated[StatusDomainSummary | str, open_enum_validator(StatusDomainSummary)]
