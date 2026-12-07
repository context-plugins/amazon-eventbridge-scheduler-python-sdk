from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ThrottlingException(SdkBaseModel):
    message: str = Field(alias="Message")


class ThrottlingExceptionDict(TypedDict):
    message: str
