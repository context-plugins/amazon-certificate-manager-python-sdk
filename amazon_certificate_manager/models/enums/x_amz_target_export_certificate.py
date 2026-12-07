from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportCertificate(str, Enum):
    CERTIFICATE_MANAGER_EXPORT_CERTIFICATE = "CertificateManager.ExportCertificate"

    __str__ = str.__str__


XAmzTargetExportCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetExportCertificate | str, open_enum_validator(XAmzTargetExportCertificate)
]
