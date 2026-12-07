from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.association_type_get_associated_package_group_result import (
    AssociationTypeGetAssociatedPackageGroupResultOrStr,
)
from .package_group_description import PackageGroupDescription, PackageGroupDescriptionDict


class GetAssociatedPackageGroupResult(SdkBaseModel):
    package_group: Optional[PackageGroupDescription] = Field(default=UNSET, alias="packageGroup")
    association_type: Optional[AssociationTypeGetAssociatedPackageGroupResultOrStr] = Field(
        default=UNSET, alias="associationType"
    )
    """Describes the strength of the association between the package and package group. A strong match is also known as
    an exact match, and a weak match is known as a relative match."""


class GetAssociatedPackageGroupResultDict(TypedDict):
    package_group: NotRequired[PackageGroupDescriptionDict]
    association_type: NotRequired[AssociationTypeGetAssociatedPackageGroupResultOrStr]
