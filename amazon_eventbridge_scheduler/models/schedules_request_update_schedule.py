from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .flexible_time_window import FlexibleTimeWindow, FlexibleTimeWindowDict
from .target import Target, TargetDict


class SchedulesRequestUpdateSchedule(SdkBaseModel):
    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the schedule group with which the schedule is associated. You must provide this value in order for
    EventBridge Scheduler to find the schedule you want to update. If you omit this value, EventBridge Scheduler assumes
    the group is associated to the default group."""

    schedule_expression: str = Field(alias="ScheduleExpression")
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
    """The description you specify for the schedule."""

    schedule_expression_timezone: Optional[str] = Field(default=UNSET, alias="ScheduleExpressionTimezone")
    """The timezone in which the scheduling expression is evaluated."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """Specifies whether the schedule is enabled or disabled."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The ARN for the customer managed KMS key that that you want EventBridge Scheduler to use to encrypt and decrypt
    your data."""

    target: Target = Field(alias="Target")
    flexible_time_window: FlexibleTimeWindow = Field(alias="FlexibleTimeWindow")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a
    client token, EventBridge Scheduler uses a randomly generated token for the request to ensure idempotency."""

    action_after_completion: Optional[str] = Field(default=UNSET, alias="ActionAfterCompletion")
    """Specifies the action that EventBridge Scheduler applies to the schedule after the schedule completes invoking the
    target."""


class SchedulesRequestUpdateScheduleDict(TypedDict):
    group_name: NotRequired[str]
    schedule_expression: str
    start_date: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    schedule_expression_timezone: NotRequired[str]
    state: NotRequired[str]
    kms_key_arn: NotRequired[str]
    target: TargetDict
    flexible_time_window: FlexibleTimeWindowDict
    client_token: NotRequired[str]
    action_after_completion: NotRequired[str]
