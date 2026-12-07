from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .flexible_time_window import FlexibleTimeWindow, FlexibleTimeWindowDict
from .target import Target, TargetDict


class GetScheduleOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the schedule."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the schedule group associated with this schedule."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the schedule."""

    schedule_expression: Optional[str] = Field(default=UNSET, alias="ScheduleExpression")
    """The expression that defines when the schedule runs. The following formats are supported. at expression -
    at(yyyy-mm-ddThh:mm:ss) rate expression - rate(value unit) cron expression - cron(fields) You can use at expressions
    to create one-time schedules that invoke a target once, at the time and in the time zone, that you specify. You can
    use rate and cron expressions to create recurring schedules. Rate-based schedules are useful when you want to invoke
    a target at regular intervals, such as every 15 minutes or every five days. Cron-based schedules are useful when you
    want to invoke a target peri"""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The date, in UTC, after which the schedule can begin invoking its target. Depending on the schedule's recurrence
    expression, invocations might occur on, or after, the StartDate you specify. EventBridge Scheduler ignores StartDate
    for one-time schedules."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The date, in UTC, before which the schedule can invoke its target. Depending on the schedule's recurrence
    expression, invocations might stop on, or before, the EndDate you specify. EventBridge Scheduler ignores EndDate for
    one-time schedules."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the schedule."""

    schedule_expression_timezone: Optional[str] = Field(default=UNSET, alias="ScheduleExpressionTimezone")
    """The timezone in which the scheduling expression is evaluated."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """Specifies whether the schedule is enabled or disabled."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The time at which the schedule was created."""

    last_modification_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModificationDate")
    """The time at which the schedule was last modified."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The ARN for a customer managed KMS Key that is be used to encrypt and decrypt your data."""

    target: Optional[Target] = Field(default=UNSET, alias="Target")
    flexible_time_window: Optional[FlexibleTimeWindow] = Field(default=UNSET, alias="FlexibleTimeWindow")
    action_after_completion: Optional[str] = Field(default=UNSET, alias="ActionAfterCompletion")
    """Indicates the action that EventBridge Scheduler applies to the schedule after the schedule completes invoking the
    target."""


class GetScheduleOutputDict(TypedDict):
    arn: NotRequired[str]
    group_name: NotRequired[str]
    name: NotRequired[str]
    schedule_expression: NotRequired[str]
    start_date: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    schedule_expression_timezone: NotRequired[str]
    state: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modification_date: NotRequired[RFC3339DateTime]
    kms_key_arn: NotRequired[str]
    target: NotRequired[TargetDict]
    flexible_time_window: NotRequired[FlexibleTimeWindowDict]
    action_after_completion: NotRequired[str]
