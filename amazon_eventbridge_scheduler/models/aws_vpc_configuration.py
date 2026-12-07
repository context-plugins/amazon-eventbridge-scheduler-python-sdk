from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsVpcConfiguration(SdkBaseModel):
    subnets: list[str] = Field(alias="Subnets")
    """Specifies the subnets associated with the task. These subnets must all be in the same VPC. You can specify as
    many as 16 subnets."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """Specifies the security groups associated with the task. These security groups must all be in the same VPC. You
    can specify as many as five security groups. If you do not specify a security group, the default security group for
    the VPC is used."""

    assign_public_ip: Optional[str] = Field(default=UNSET, alias="AssignPublicIp")
    """Specifies whether the task's elastic network interface receives a public IP address. You can specify ENABLED only
    when LaunchType in EcsParameters is set to FARGATE."""


class AwsVpcConfigurationDict(TypedDict):
    subnets: list[str]
    security_groups: NotRequired[list[str]]
    assign_public_ip: NotRequired[str]
