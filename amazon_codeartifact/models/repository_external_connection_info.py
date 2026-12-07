from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.package_format import PackageFormatOrStr
from .enums.status_code_artifact_repositories_api import StatusCodeArtifactRepositoriesApiOrStr


class RepositoryExternalConnectionInfo(SdkBaseModel):
    external_connection_name: Optional[str] = Field(default=UNSET, alias="externalConnectionName")
    """The name of the external connection associated with a repository."""

    package_format: Optional[PackageFormatOrStr] = Field(default=UNSET, alias="packageFormat")
    """The package format associated with a repository's external connection. The valid package formats are: npm: A Node
    Package Manager (npm) package. pypi: A Python Package Index (PyPI) package. maven: A Maven package that contains
    compiled code in a distributable format, such as a JAR file. nuget: A NuGet package. generic: A generic package.
    ruby: A Ruby package. swift: A Swift package. cargo: A Cargo package."""

    status: Optional[StatusCodeArtifactRepositoriesApiOrStr] = UNSET
    """The status of the external connection of a repository. There is one valid value, Available."""


class RepositoryExternalConnectionInfoDict(TypedDict):
    external_connection_name: NotRequired[str]
    package_format: NotRequired[PackageFormatOrStr]
    status: NotRequired[StatusCodeArtifactRepositoriesApiOrStr]
