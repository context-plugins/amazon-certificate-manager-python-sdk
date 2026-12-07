from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationMethodAcmCertificateMetadataFilter(str, Enum):
    """Filter by validation method."""

    EMAIL = "EMAIL"
    DNS = "DNS"
    HTTP = "HTTP"

    __str__ = str.__str__


ValidationMethodAcmCertificateMetadataFilterOrStr: TypeAlias = Annotated[
    ValidationMethodAcmCertificateMetadataFilter | str,
    open_enum_validator(ValidationMethodAcmCertificateMetadataFilter),
]
