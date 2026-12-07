from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_origin_configuration import PackageOriginConfiguration, PackageOriginConfigurationDict


class PutPackageOriginConfigurationResult(SdkBaseModel):
    origin_configuration: Optional[PackageOriginConfiguration] = Field(default=UNSET, alias="originConfiguration")


class PutPackageOriginConfigurationResultDict(TypedDict):
    origin_configuration: NotRequired[PackageOriginConfigurationDict]
