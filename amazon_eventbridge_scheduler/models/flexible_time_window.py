from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlexibleTimeWindow(SdkBaseModel):
    mode: str = Field(alias="Mode")
    """Determines whether the schedule is invoked within a flexible time window."""

    maximum_window_in_minutes: Optional[int] = Field(default=UNSET, alias="MaximumWindowInMinutes")
    """The maximum time window during which a schedule can be invoked."""


class FlexibleTimeWindowDict(TypedDict):
    mode: str
    maximum_window_in_minutes: NotRequired[int]
