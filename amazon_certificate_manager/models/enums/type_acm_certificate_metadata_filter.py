from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAcmCertificateMetadataFilter(str, Enum):
    """Filter by certificate type."""

    IMPORTED = "IMPORTED"
    AMAZON_ISSUED = "AMAZON_ISSUED"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


TypeAcmCertificateMetadataFilterOrStr: TypeAlias = Annotated[
    TypeAcmCertificateMetadataFilter | str, open_enum_validator(TypeAcmCertificateMetadataFilter)
]
