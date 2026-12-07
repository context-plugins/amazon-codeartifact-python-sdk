from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeArtifactRepositoriesApi(str, Enum):
    """The status of the external connection of a repository. There is one valid value, Available."""

    AVAILABLE = "Available"

    __str__ = str.__str__


StatusCodeArtifactRepositoriesApiOrStr: TypeAlias = Annotated[
    StatusCodeArtifactRepositoriesApi | str, open_enum_validator(StatusCodeArtifactRepositoriesApi)
]
