from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointType(str, Enum):
    DUALSTACK = "dualstack"
    IPV4 = "ipv4"

    __str__ = str.__str__


EndpointTypeOrStr: TypeAlias = Annotated[EndpointType | str, open_enum_validator(EndpointType)]
