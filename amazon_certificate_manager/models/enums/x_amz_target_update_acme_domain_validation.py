from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAcmeDomainValidation(str, Enum):
    CERTIFICATE_MANAGER_UPDATE_ACME_DOMAIN_VALIDATION = "CertificateManager.UpdateAcmeDomainValidation"

    __str__ = str.__str__


XAmzTargetUpdateAcmeDomainValidationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAcmeDomainValidation | str, open_enum_validator(XAmzTargetUpdateAcmeDomainValidation)
]
