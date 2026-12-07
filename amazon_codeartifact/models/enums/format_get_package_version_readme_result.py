from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatGetPackageVersionReadmeResult(str, Enum):
    """The format of the package with the requested readme file."""

    NPM = "npm"
    PYPI = "pypi"
    MAVEN = "maven"
    NUGET = "nuget"
    GENERIC = "generic"
    RUBY = "ruby"
    SWIFT = "swift"
    CARGO = "cargo"

    __str__ = str.__str__


FormatGetPackageVersionReadmeResultOrStr: TypeAlias = Annotated[
    FormatGetPackageVersionReadmeResult | str, open_enum_validator(FormatGetPackageVersionReadmeResult)
]
