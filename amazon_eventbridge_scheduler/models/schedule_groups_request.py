from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ScheduleGroupsRequest(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of tags to associate with the schedule group."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a
    client token, EventBridge Scheduler uses a randomly generated token for the request to ensure idempotency."""


class ScheduleGroupsRequestDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    client_token: NotRequired[str]
