from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .placement_constraint import PlacementConstraint, PlacementConstraintDict
from .placement_strategy import PlacementStrategy, PlacementStrategyDict


class EcsParameters(SdkBaseModel):
    task_definition_arn: str = Field(alias="TaskDefinitionArn")
    """The Amazon Resource Name (ARN) of the task definition to use if the event target is an Amazon ECS task."""

    task_count: Optional[int] = Field(default=UNSET, alias="TaskCount")
    """The number of tasks to create based on TaskDefinition. The default is 1."""

    launch_type: Optional[str] = Field(default=UNSET, alias="LaunchType")
    """Specifies the launch type on which your task is running. The launch type that you specify here must match one of
    the launch type (compatibilities) of the target task. The FARGATE value is supported only in the Regions where
    Fargate with Amazon ECS is supported. For more information, see AWS Fargate on Amazon ECS in the Amazon ECS
    Developer Guide."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="NetworkConfiguration")
    platform_version: Optional[str] = Field(default=UNSET, alias="PlatformVersion")
    """Specifies the platform version for the task. Specify only the numeric portion of the platform version, such as
    1.1.0."""

    group: Optional[str] = Field(default=UNSET, alias="Group")
    """Specifies an ECS task group for the task. The maximum length is 255 characters."""

    capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="CapacityProviderStrategy"
    )
    """The capacity provider strategy to use for the task."""

    enable_ecs_managed_tags: Optional[bool] = Field(default=UNSET, alias="EnableECSManagedTags")
    """Specifies whether to enable Amazon ECS managed tags for the task. For more information, see Tagging Your Amazon
    ECS Resources in the Amazon ECS Developer Guide."""

    enable_execute_command: Optional[bool] = Field(default=UNSET, alias="EnableExecuteCommand")
    """Whether or not to enable the execute command functionality for the containers in this task. If true, this enables
    execute command functionality on all containers in the task."""

    placement_constraints: Optional[list[PlacementConstraint]] = Field(default=UNSET, alias="PlacementConstraints")
    """An array of placement constraint objects to use for the task. You can specify up to 10 constraints per task
    (including constraints in the task definition and those specified at runtime)."""

    placement_strategy: Optional[list[PlacementStrategy]] = Field(default=UNSET, alias="PlacementStrategy")
    """The task placement strategy for a task or service."""

    propagate_tags: Optional[str] = Field(default=UNSET, alias="PropagateTags")
    """Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags
    are not propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task
    creation, use Amazon ECS's TagResource API action."""

    reference_id: Optional[str] = Field(default=UNSET, alias="ReferenceId")
    """The reference ID to use for the task."""

    tags: Optional[list[str]] = Field(default=UNSET, alias="Tags")
    """The metadata that you apply to the task to help you categorize and organize them. Each tag consists of a key and
    an optional value, both of which you define. For more information, see RunTask in the Amazon ECS API Reference."""


class EcsParametersDict(TypedDict):
    task_definition_arn: str
    task_count: NotRequired[int]
    launch_type: NotRequired[str]
    network_configuration: NotRequired[NetworkConfigurationDict]
    platform_version: NotRequired[str]
    group: NotRequired[str]
    capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    enable_ecs_managed_tags: NotRequired[bool]
    enable_execute_command: NotRequired[bool]
    placement_constraints: NotRequired[list[PlacementConstraintDict]]
    placement_strategy: NotRequired[list[PlacementStrategyDict]]
    propagate_tags: NotRequired[str]
    reference_id: NotRequired[str]
    tags: NotRequired[list[str]]
