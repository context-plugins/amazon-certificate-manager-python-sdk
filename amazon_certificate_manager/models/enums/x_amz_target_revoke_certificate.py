from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRevokeCertificate(str, Enum):
    CERTIFICATE_MANAGER_REVOKE_CERTIFICATE = "CertificateManager.RevokeCertificate"

    __str__ = str.__str__


XAmzTargetRevokeCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetRevokeCertificate | str, open_enum_validator(XAmzTargetRevokeCertificate)
]
