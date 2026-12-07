from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationMethodRequestCertificateRequest(str, Enum):
    """The method you want to use if you are requesting a public certificate to validate that you own or control domain.
    You can validate with DNS or validate with email. We recommend that you use DNS validation."""

    EMAIL = "EMAIL"
    DNS = "DNS"
    HTTP = "HTTP"

    __str__ = str.__str__


ValidationMethodRequestCertificateRequestOrStr: TypeAlias = Annotated[
    ValidationMethodRequestCertificateRequest | str, open_enum_validator(ValidationMethodRequestCertificateRequest)
]
