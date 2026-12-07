from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagsRequest(SdkBaseModel):
    tags: list[TagModel] = Field(alias="Tags")
    """The list of tags to associate with the schedule group."""


class TagsRequestDict(TypedDict):
    tags: list[TagModelDict]
