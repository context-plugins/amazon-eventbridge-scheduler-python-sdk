from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateScheduleOutput(SdkBaseModel):
    schedule_arn: str = Field(alias="ScheduleArn")
    """The Amazon Resource Name (ARN) of the schedule."""


class CreateScheduleOutputDict(TypedDict):
    schedule_arn: str
