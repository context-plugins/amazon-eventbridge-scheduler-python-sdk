from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SqsParameters(SdkBaseModel):
    message_group_id: Optional[str] = Field(default=UNSET, alias="MessageGroupId")
    """The FIFO message group ID to use as the target."""


class SqsParametersDict(TypedDict):
    message_group_id: NotRequired[str]
