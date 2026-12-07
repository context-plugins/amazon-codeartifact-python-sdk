from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatCodeArtifactPackageApi(str, Enum):
    """The format of the package."""

    NPM = "npm"
    PYPI = "pypi"
    MAVEN = "maven"
    NUGET = "nuget"
    GENERIC = "generic"
    RUBY = "ruby"
    SWIFT = "swift"
    CARGO = "cargo"

    __str__ = str.__str__


FormatCodeArtifactPackageApiOrStr: TypeAlias = Annotated[
    FormatCodeArtifactPackageApi | str, open_enum_validator(FormatCodeArtifactPackageApi)
]
