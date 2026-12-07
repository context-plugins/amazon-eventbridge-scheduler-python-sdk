from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schedule_group_summary import ScheduleGroupSummary, ScheduleGroupSummaryDict


class ListScheduleGroupsOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Indicates whether there are additional results to retrieve. If the value is null, there are no more results."""

    schedule_groups: list[ScheduleGroupSummary] = Field(alias="ScheduleGroups")
    """The schedule groups that match the specified criteria."""


class ListScheduleGroupsOutputDict(TypedDict):
    next_token: NotRequired[str]
    schedule_groups: list[ScheduleGroupSummaryDict]
