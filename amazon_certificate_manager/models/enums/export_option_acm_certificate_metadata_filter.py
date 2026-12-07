from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExportOptionAcmCertificateMetadataFilter(str, Enum):
    """Filter by certificate export option."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ExportOptionAcmCertificateMetadataFilterOrStr: TypeAlias = Annotated[
    ExportOptionAcmCertificateMetadataFilter | str, open_enum_validator(ExportOptionAcmCertificateMetadataFilter)
]
