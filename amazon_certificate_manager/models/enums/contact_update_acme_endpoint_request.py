from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactUpdateAcmeEndpointRequest(str, Enum):
    """The updated contact requirement."""

    REQUIRED = "REQUIRED"
    NOT_REQUIRED = "NOT_REQUIRED"

    __str__ = str.__str__


ContactUpdateAcmeEndpointRequestOrStr: TypeAlias = Annotated[
    ContactUpdateAcmeEndpointRequest | str, open_enum_validator(ContactUpdateAcmeEndpointRequest)
]
