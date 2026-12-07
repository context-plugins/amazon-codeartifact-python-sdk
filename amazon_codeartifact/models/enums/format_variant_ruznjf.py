from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatVariantRuznjf(str, Enum):
    """The format of the package version."""

    NPM = "npm"
    PYPI = "pypi"
    MAVEN = "maven"
    NUGET = "nuget"
    GENERIC = "generic"
    RUBY = "ruby"
    SWIFT = "swift"
    CARGO = "cargo"

    __str__ = str.__str__


FormatVariantRuznjfOrStr: TypeAlias = Annotated[FormatVariantRuznjf | str, open_enum_validator(FormatVariantRuznjf)]
