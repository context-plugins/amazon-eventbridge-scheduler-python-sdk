from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .target_summary import TargetSummary, TargetSummaryDict


class ScheduleSummary(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the schedule."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the schedule."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the schedule group associated with this schedule."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """Specifies whether the schedule is enabled or disabled."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The time at which the schedule was created."""

    last_modification_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModificationDate")
    """The time at which the schedule was last modified."""

    target: Optional[TargetSummary] = Field(default=UNSET, alias="Target")


class ScheduleSummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    group_name: NotRequired[str]
    state: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modification_date: NotRequired[RFC3339DateTime]
    target: NotRequired[TargetSummaryDict]
