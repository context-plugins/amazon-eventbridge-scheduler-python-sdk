from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateScheduleOutput(SdkBaseModel):
    schedule_arn: str = Field(alias="ScheduleArn")
    """The Amazon Resource Name (ARN) of the schedule that you updated."""


class UpdateScheduleOutputDict(TypedDict):
    schedule_arn: str
