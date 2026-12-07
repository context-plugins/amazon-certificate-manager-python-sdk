from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactCreateAcmeEndpointRequest(str, Enum):
    """Specifies whether ACME clients must provide contact information during account registration."""

    REQUIRED = "REQUIRED"
    NOT_REQUIRED = "NOT_REQUIRED"

    __str__ = str.__str__


ContactCreateAcmeEndpointRequestOrStr: TypeAlias = Annotated[
    ContactCreateAcmeEndpointRequest | str, open_enum_validator(ContactCreateAcmeEndpointRequest)
]
