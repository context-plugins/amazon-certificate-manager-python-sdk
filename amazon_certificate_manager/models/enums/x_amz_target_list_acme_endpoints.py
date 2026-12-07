from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAcmeEndpoints(str, Enum):
    CERTIFICATE_MANAGER_LIST_ACME_ENDPOINTS = "CertificateManager.ListAcmeEndpoints"

    __str__ = str.__str__


XAmzTargetListAcmeEndpointsOrStr: TypeAlias = Annotated[
    XAmzTargetListAcmeEndpoints | str, open_enum_validator(XAmzTargetListAcmeEndpoints)
]
