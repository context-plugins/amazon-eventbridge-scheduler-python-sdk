from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateScheduleGroupOutput(SdkBaseModel):
    schedule_group_arn: str = Field(alias="ScheduleGroupArn")
    """The Amazon Resource Name (ARN) of the schedule group."""


class CreateScheduleGroupOutputDict(TypedDict):
    schedule_group_arn: str
