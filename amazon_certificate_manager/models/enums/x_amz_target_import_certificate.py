from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetImportCertificate(str, Enum):
    CERTIFICATE_MANAGER_IMPORT_CERTIFICATE = "CertificateManager.ImportCertificate"

    __str__ = str.__str__


XAmzTargetImportCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetImportCertificate | str, open_enum_validator(XAmzTargetImportCertificate)
]
