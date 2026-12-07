from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlacementConstraint(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of constraint. Use distinctInstance to ensure that each task in a particular group is running on a
    different container instance. Use memberOf to restrict the selection to a group of valid candidates."""

    expression: Optional[str] = UNSET
    """A cluster query language expression to apply to the constraint. You cannot specify an expression if the
    constraint type is distinctInstance. For more information, see Cluster query language in the Amazon ECS Developer
    Guide."""


class PlacementConstraintDict(TypedDict):
    type_: NotRequired[str]
    expression: NotRequired[str]
