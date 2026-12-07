from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RenewalStatusAcmCertificateMetadataFilter(str, Enum):
    """Filter by certificate renewal status."""

    PENDING_AUTO_RENEWAL = "PENDING_AUTO_RENEWAL"
    PENDING_VALIDATION = "PENDING_VALIDATION"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


RenewalStatusAcmCertificateMetadataFilterOrStr: TypeAlias = Annotated[
    RenewalStatusAcmCertificateMetadataFilter | str, open_enum_validator(RenewalStatusAcmCertificateMetadataFilter)
]
