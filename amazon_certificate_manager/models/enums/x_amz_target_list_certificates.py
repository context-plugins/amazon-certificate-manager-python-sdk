from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCertificates(str, Enum):
    CERTIFICATE_MANAGER_LIST_CERTIFICATES = "CertificateManager.ListCertificates"

    __str__ = str.__str__


XAmzTargetListCertificatesOrStr: TypeAlias = Annotated[
    XAmzTargetListCertificates | str, open_enum_validator(XAmzTargetListCertificates)
]
