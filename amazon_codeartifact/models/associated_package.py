from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.association_type import AssociationTypeOrStr
from .enums.format import FormatOrStr


class AssociatedPackage(SdkBaseModel):
    format: Optional[FormatOrStr] = UNSET
    """A format that specifies the type of the associated package."""

    namespace: Optional[str] = UNSET
    """The namespace of the associated package. The package component that specifies its namespace depends on its type.
    For example: The namespace of a Maven package version is its groupId. The namespace of an npm or Swift package
    version is its scope. The namespace of a generic package is its namespace. Python, NuGet, Ruby, and Cargo package
    versions do not contain a corresponding component, package versions of those formats do not have a namespace."""

    package: Optional[str] = UNSET
    """The name of the associated package."""

    association_type: Optional[AssociationTypeOrStr] = Field(default=UNSET, alias="associationType")
    """Describes the strength of the association between the package and package group. A strong match can be thought of
    as an exact match, and a weak match can be thought of as a variation match, for example, the package name matches a
    variation of the package group pattern. For more information about package group pattern matching, including strong
    and weak matches, see Package group definition syntax and matching behavior in the CodeArtifact User Guide."""


class AssociatedPackageDict(TypedDict):
    format: NotRequired[FormatOrStr]
    namespace: NotRequired[str]
    package: NotRequired[str]
    association_type: NotRequired[AssociationTypeOrStr]
