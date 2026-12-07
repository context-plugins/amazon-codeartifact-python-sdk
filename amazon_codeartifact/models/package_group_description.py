from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .package_group_origin_configuration import PackageGroupOriginConfiguration, PackageGroupOriginConfigurationDict
from .package_group_reference import PackageGroupReference, PackageGroupReferenceDict


class PackageGroupDescription(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the package group."""

    pattern: Optional[str] = UNSET
    """The pattern of the package group. The pattern determines which packages are associated with the package group."""

    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The name of the domain that contains the package group."""

    domain_owner: Optional[str] = Field(default=UNSET, alias="domainOwner")
    """The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes
    or spaces."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdTime")
    """A timestamp that represents the date and time the package group was created."""

    contact_info: Optional[str] = Field(default=UNSET, alias="contactInfo")
    """The contact information of the package group."""

    description: Optional[str] = UNSET
    """The description of the package group."""

    origin_configuration: Optional[PackageGroupOriginConfiguration] = Field(default=UNSET, alias="originConfiguration")
    parent: Optional[PackageGroupReference] = UNSET


class PackageGroupDescriptionDict(TypedDict):
    arn: NotRequired[str]
    pattern: NotRequired[str]
    domain_name: NotRequired[str]
    domain_owner: NotRequired[str]
    created_time: NotRequired[RFC3339DateTime]
    contact_info: NotRequired[str]
    description: NotRequired[str]
    origin_configuration: NotRequired[PackageGroupOriginConfigurationDict]
    parent: NotRequired[PackageGroupReferenceDict]
