from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAcmCertificateMetadataFilter(str, Enum):
    """Filter by certificate status."""

    PENDING_VALIDATION = "PENDING_VALIDATION"
    ISSUED = "ISSUED"
    INACTIVE = "INACTIVE"
    EXPIRED = "EXPIRED"
    VALIDATION_TIMED_OUT = "VALIDATION_TIMED_OUT"
    REVOKED = "REVOKED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAcmCertificateMetadataFilterOrStr: TypeAlias = Annotated[
    StatusAcmCertificateMetadataFilter | str, open_enum_validator(StatusAcmCertificateMetadataFilter)
]
