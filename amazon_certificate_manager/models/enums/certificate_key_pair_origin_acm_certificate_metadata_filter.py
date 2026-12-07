from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateKeyPairOriginAcmCertificateMetadataFilter(str, Enum):
    """Filter by certificate key pair origin."""

    AWS_MANAGED = "AWS_MANAGED"
    ACME = "ACME"
    CUSTOMER_PROVIDED = "CUSTOMER_PROVIDED"

    __str__ = str.__str__


CertificateKeyPairOriginAcmCertificateMetadataFilterOrStr: TypeAlias = Annotated[
    CertificateKeyPairOriginAcmCertificateMetadataFilter | str,
    open_enum_validator(CertificateKeyPairOriginAcmCertificateMetadataFilter),
]
