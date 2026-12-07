from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatPackageDescription(str, Enum):
    """A format that specifies the type of the package."""

    NPM = "npm"
    PYPI = "pypi"
    MAVEN = "maven"
    NUGET = "nuget"
    GENERIC = "generic"
    RUBY = "ruby"
    SWIFT = "swift"
    CARGO = "cargo"

    __str__ = str.__str__


FormatPackageDescriptionOrStr: TypeAlias = Annotated[
    FormatPackageDescription | str, open_enum_validator(FormatPackageDescription)
]
