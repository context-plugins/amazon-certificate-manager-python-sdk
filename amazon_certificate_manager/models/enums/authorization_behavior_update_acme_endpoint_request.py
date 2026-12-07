from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizationBehaviorUpdateAcmeEndpointRequest(str, Enum):
    """The updated authorization behavior."""

    PRE_APPROVED = "PRE_APPROVED"

    __str__ = str.__str__


AuthorizationBehaviorUpdateAcmeEndpointRequestOrStr: TypeAlias = Annotated[
    AuthorizationBehaviorUpdateAcmeEndpointRequest | str,
    open_enum_validator(AuthorizationBehaviorUpdateAcmeEndpointRequest),
]
