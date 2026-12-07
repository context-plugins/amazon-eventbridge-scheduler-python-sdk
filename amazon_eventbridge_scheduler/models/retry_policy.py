from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetryPolicy(SdkBaseModel):
    maximum_event_age_in_seconds: Optional[int] = Field(default=UNSET, alias="MaximumEventAgeInSeconds")
    """The maximum amount of time, in seconds, to continue to make retry attempts."""

    maximum_retry_attempts: Optional[int] = Field(default=UNSET, alias="MaximumRetryAttempts")
    """The maximum number of retry attempts to make before the request fails. Retry attempts with exponential backoff
    continue until either the maximum number of attempts is made or until the duration of the MaximumEventAgeInSeconds
    is reached."""


class RetryPolicyDict(TypedDict):
    maximum_event_age_in_seconds: NotRequired[int]
    maximum_retry_attempts: NotRequired[int]
