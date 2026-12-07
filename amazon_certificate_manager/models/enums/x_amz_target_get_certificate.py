from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCertificate(str, Enum):
    CERTIFICATE_MANAGER_GET_CERTIFICATE = "CertificateManager.GetCertificate"

    __str__ = str.__str__


XAmzTargetGetCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetGetCertificate | str, open_enum_validator(XAmzTargetGetCertificate)
]
