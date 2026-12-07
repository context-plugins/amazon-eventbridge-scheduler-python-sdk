from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetScheduleGroupOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the schedule group."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the schedule group."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """Specifies the state of the schedule group."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The time at which the schedule group was created."""

    last_modification_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModificationDate")
    """The time at which the schedule group was last modified."""


class GetScheduleGroupOutputDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    state: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modification_date: NotRequired[RFC3339DateTime]
