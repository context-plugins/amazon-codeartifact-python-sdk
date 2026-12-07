from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PackageFormat(str, Enum):
    """The package format associated with a repository's external connection. The valid package formats are: npm: A Node
    Package Manager (npm) package. pypi: A Python Package Index (PyPI) package. maven: A Maven package that contains
    compiled code in a distributable format, such as a JAR file. nuget: A NuGet package. generic: A generic package.
    ruby: A Ruby package. swift: A Swift package. cargo: A Cargo package."""

    NPM = "npm"
    PYPI = "pypi"
    MAVEN = "maven"
    NUGET = "nuget"
    GENERIC = "generic"
    RUBY = "ruby"
    SWIFT = "swift"
    CARGO = "cargo"

    __str__ = str.__str__


PackageFormatOrStr: TypeAlias = Annotated[PackageFormat | str, open_enum_validator(PackageFormat)]
