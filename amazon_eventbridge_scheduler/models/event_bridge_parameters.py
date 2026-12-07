from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EventBridgeParameters(SdkBaseModel):
    detail_type: str = Field(alias="DetailType")
    """A free-form string, with a maximum of 128 characters, used to decide what fields to expect in the event
    detail."""

    source: str = Field(alias="Source")
    """The source of the event."""


class EventBridgeParametersDict(TypedDict):
    detail_type: str
    source: str
