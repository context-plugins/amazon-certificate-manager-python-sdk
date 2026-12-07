from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAcmeEndpoint(str, Enum):
    CERTIFICATE_MANAGER_UPDATE_ACME_ENDPOINT = "CertificateManager.UpdateAcmeEndpoint"

    __str__ = str.__str__


XAmzTargetUpdateAcmeEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAcmeEndpoint | str, open_enum_validator(XAmzTargetUpdateAcmeEndpoint)
]
