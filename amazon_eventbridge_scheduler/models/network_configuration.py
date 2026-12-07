from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_vpc_configuration import AwsVpcConfiguration, AwsVpcConfigurationDict


class NetworkConfiguration(SdkBaseModel):
    awsvpc_configuration: Optional[AwsVpcConfiguration] = Field(default=UNSET, alias="awsvpcConfiguration")


class NetworkConfigurationDict(TypedDict):
    awsvpc_configuration: NotRequired[AwsVpcConfigurationDict]
