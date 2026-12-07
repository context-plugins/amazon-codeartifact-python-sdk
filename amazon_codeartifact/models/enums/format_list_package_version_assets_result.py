from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatListPackageVersionAssetsResult(str, Enum):
    """The format of the package that contains the requested package version assets."""

    NPM = "npm"
    PYPI = "pypi"
    MAVEN = "maven"
    NUGET = "nuget"
    GENERIC = "generic"
    RUBY = "ruby"
    SWIFT = "swift"
    CARGO = "cargo"

    __str__ = str.__str__


FormatListPackageVersionAssetsResultOrStr: TypeAlias = Annotated[
    FormatListPackageVersionAssetsResult | str, open_enum_validator(FormatListPackageVersionAssetsResult)
]
