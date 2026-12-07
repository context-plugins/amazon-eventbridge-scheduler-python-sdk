from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dead_letter_config import DeadLetterConfig, DeadLetterConfigDict
from .ecs_parameters import EcsParameters, EcsParametersDict
from .event_bridge_parameters import EventBridgeParameters, EventBridgeParametersDict
from .kinesis_parameters import KinesisParameters, KinesisParametersDict
from .retry_policy import RetryPolicy, RetryPolicyDict
from .sage_maker_pipeline_parameters import SageMakerPipelineParameters, SageMakerPipelineParametersDict
from .sqs_parameters import SqsParameters, SqsParametersDict


class Target(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the target."""

    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that EventBridge Scheduler will use for this target when the
    schedule is invoked."""

    dead_letter_config: Optional[DeadLetterConfig] = Field(default=UNSET, alias="DeadLetterConfig")
    retry_policy: Optional[RetryPolicy] = Field(default=UNSET, alias="RetryPolicy")
    input: Optional[str] = Field(default=UNSET, alias="Input")
    """The text, or well-formed JSON, passed to the target. If you are configuring a templated Lambda, AWS Step
    Functions, or Amazon EventBridge target, the input must be a well-formed JSON. For all other target types, a JSON is
    not required. If you do not specify anything for this field, EventBridge Scheduler delivers a default notification
    to the target."""

    ecs_parameters: Optional[EcsParameters] = Field(default=UNSET, alias="EcsParameters")
    event_bridge_parameters: Optional[EventBridgeParameters] = Field(default=UNSET, alias="EventBridgeParameters")
    kinesis_parameters: Optional[KinesisParameters] = Field(default=UNSET, alias="KinesisParameters")
    sage_maker_pipeline_parameters: Optional[SageMakerPipelineParameters] = Field(
        default=UNSET, alias="SageMakerPipelineParameters"
    )
    sqs_parameters: Optional[SqsParameters] = Field(default=UNSET, alias="SqsParameters")


class TargetDict(TypedDict):
    arn: str
    role_arn: str
    dead_letter_config: NotRequired[DeadLetterConfigDict]
    retry_policy: NotRequired[RetryPolicyDict]
    input: NotRequired[str]
    ecs_parameters: NotRequired[EcsParametersDict]
    event_bridge_parameters: NotRequired[EventBridgeParametersDict]
    kinesis_parameters: NotRequired[KinesisParametersDict]
    sage_maker_pipeline_parameters: NotRequired[SageMakerPipelineParametersDict]
    sqs_parameters: NotRequired[SqsParametersDict]
