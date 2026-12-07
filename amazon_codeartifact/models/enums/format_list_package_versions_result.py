from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatListPackageVersionsResult(str, Enum):
    """A format of the package."""

    NPM = "npm"
    PYPI = "pypi"
    MAVEN = "maven"
    NUGET = "nuget"
    GENERIC = "generic"
    RUBY = "ruby"
    SWIFT = "swift"
    CARGO = "cargo"

    __str__ = str.__str__


FormatListPackageVersionsResultOrStr: TypeAlias = Annotated[
    FormatListPackageVersionsResult | str, open_enum_validator(FormatListPackageVersionsResult)
]
