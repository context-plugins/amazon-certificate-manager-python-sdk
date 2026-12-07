from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSearchCertificates(str, Enum):
    CERTIFICATE_MANAGER_SEARCH_CERTIFICATES = "CertificateManager.SearchCertificates"

    __str__ = str.__str__


XAmzTargetSearchCertificatesOrStr: TypeAlias = Annotated[
    XAmzTargetSearchCertificates | str, open_enum_validator(XAmzTargetSearchCertificates)
]
