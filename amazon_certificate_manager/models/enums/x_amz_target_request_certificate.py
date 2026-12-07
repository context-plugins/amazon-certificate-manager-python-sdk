from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRequestCertificate(str, Enum):
    CERTIFICATE_MANAGER_REQUEST_CERTIFICATE = "CertificateManager.RequestCertificate"

    __str__ = str.__str__


XAmzTargetRequestCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetRequestCertificate | str, open_enum_validator(XAmzTargetRequestCertificate)
]
