from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeCertificate(str, Enum):
    CERTIFICATE_MANAGER_DESCRIBE_CERTIFICATE = "CertificateManager.DescribeCertificate"

    __str__ = str.__str__


XAmzTargetDescribeCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeCertificate | str, open_enum_validator(XAmzTargetDescribeCertificate)
]
