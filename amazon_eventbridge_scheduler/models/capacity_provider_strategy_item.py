from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityProviderStrategyItem(SdkBaseModel):
    capacity_provider: str = Field(alias="capacityProvider")
    """The short name of the capacity provider."""

    weight: Optional[int] = UNSET
    """The weight value designates the relative percentage of the total number of tasks launched that should use the
    specified capacity provider. The weight value is taken into consideration after the base value, if defined, is
    satisfied."""

    base: Optional[int] = UNSET
    """The base value designates how many tasks, at a minimum, to run on the specified capacity provider. Only one
    capacity provider in a capacity provider strategy can have a base defined. If no value is specified, the default
    value of 0 is used."""


class CapacityProviderStrategyItemDict(TypedDict):
    capacity_provider: str
    weight: NotRequired[int]
    base: NotRequired[int]
