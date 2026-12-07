from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SageMakerPipelineParameter(SdkBaseModel):
    name: str = Field(alias="Name")
    """Name of parameter to start execution of a SageMaker Model Building Pipeline."""

    value: str = Field(alias="Value")
    """Value of parameter to start execution of a SageMaker Model Building Pipeline."""


class SageMakerPipelineParameterDict(TypedDict):
    name: str
    value: str
