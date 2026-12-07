from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateKeyPairOriginListCertificatesRequest(str, Enum):
    AWS_MANAGED = "AWS_MANAGED"
    ACME = "ACME"
    CUSTOMER_PROVIDED = "CUSTOMER_PROVIDED"

    __str__ = str.__str__


CertificateKeyPairOriginListCertificatesRequestOrStr: TypeAlias = Annotated[
    CertificateKeyPairOriginListCertificatesRequest | str,
    open_enum_validator(CertificateKeyPairOriginListCertificatesRequest),
]
