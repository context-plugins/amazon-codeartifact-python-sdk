from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceType(str, Enum):
    """The type of Amazon Web Services resource."""

    DOMAIN = "domain"
    REPOSITORY = "repository"
    PACKAGE = "package"
    PACKAGE_VERSION = "package-version"
    ASSET = "asset"

    __str__ = str.__str__


ResourceTypeOrStr: TypeAlias = Annotated[ResourceType | str, open_enum_validator(ResourceType)]
