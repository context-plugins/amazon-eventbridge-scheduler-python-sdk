from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KinesisParameters(SdkBaseModel):
    partition_key: str = Field(alias="PartitionKey")
    """Specifies the shard to which EventBridge Scheduler sends the event. For more information, see Amazon Kinesis Data
    Streams terminology and concepts in the Amazon Kinesis Streams Developer Guide."""


class KinesisParametersDict(TypedDict):
    partition_key: str
