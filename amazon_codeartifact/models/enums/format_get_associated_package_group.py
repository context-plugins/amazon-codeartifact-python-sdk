from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatGetAssociatedPackageGroup(str, Enum):
    NPM = "npm"
    PYPI = "pypi"
    MAVEN = "maven"
    NUGET = "nuget"
    GENERIC = "generic"
    RUBY = "ruby"
    SWIFT = "swift"
    CARGO = "cargo"

    __str__ = str.__str__


FormatGetAssociatedPackageGroupOrStr: TypeAlias = Annotated[
    FormatGetAssociatedPackageGroup | str, open_enum_validator(FormatGetAssociatedPackageGroup)
]
