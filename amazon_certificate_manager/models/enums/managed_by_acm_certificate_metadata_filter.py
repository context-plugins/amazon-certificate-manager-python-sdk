from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedByAcmCertificateMetadataFilter(str, Enum):
    """Filter by the entity that manages the certificate."""

    CLOUDFRONT = "CLOUDFRONT"

    __str__ = str.__str__


ManagedByAcmCertificateMetadataFilterOrStr: TypeAlias = Annotated[
    ManagedByAcmCertificateMetadataFilter | str, open_enum_validator(ManagedByAcmCertificateMetadataFilter)
]
