from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schedule_summary import ScheduleSummary, ScheduleSummaryDict


class ListSchedulesOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Indicates whether there are additional results to retrieve. If the value is null, there are no more results."""

    schedules: list[ScheduleSummary] = Field(alias="Schedules")
    """The schedules that match the specified criteria."""


class ListSchedulesOutputDict(TypedDict):
    next_token: NotRequired[str]
    schedules: list[ScheduleSummaryDict]
