from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatListPackageVersionDependenciesResult(str, Enum):
    """A format that specifies the type of the package that contains the returned dependencies."""

    NPM = "npm"
    PYPI = "pypi"
    MAVEN = "maven"
    NUGET = "nuget"
    GENERIC = "generic"
    RUBY = "ruby"
    SWIFT = "swift"
    CARGO = "cargo"

    __str__ = str.__str__


FormatListPackageVersionDependenciesResultOrStr: TypeAlias = Annotated[
    FormatListPackageVersionDependenciesResult | str, open_enum_validator(FormatListPackageVersionDependenciesResult)
]
