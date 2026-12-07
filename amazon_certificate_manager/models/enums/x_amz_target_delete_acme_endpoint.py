from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAcmeEndpoint(str, Enum):
    CERTIFICATE_MANAGER_DELETE_ACME_ENDPOINT = "CertificateManager.DeleteAcmeEndpoint"

    __str__ = str.__str__


XAmzTargetDeleteAcmeEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAcmeEndpoint | str, open_enum_validator(XAmzTargetDeleteAcmeEndpoint)
]
